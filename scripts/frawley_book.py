"""Test John Frawley's *Sports Astrology* (2007) against the bookmaker odds, rule by rule.

Engine 3 already applies the book's ch. 2 method (chart for the kickoff) to pick a winner; the corpus
stores only each doctrine's sign, so the book's other claims were never tested. This script reruns
the engine on every corpus match, keeping testimony counts and its predicted score, then tests:

  * machine-learned: walk-forward logistic models (odds alone vs odds + Frawley's testimonies) for
    result, favourite / underdog scores, both teams score, over 1.5 / 2.5 / 3.5;
  * the book's rules as written (ch. 2, pp. 91-92): no testimony for a side -> it fails to score;
    a gridlocked chart -> 0-0 / few goals; many testimonies -> many goals; balanced -> draw;
  * his exact-score guesses against the odds' most likely score;
  * his own caveat that the method fails when many games kick off together (Saturday 3pm) and
    works for lone fixtures.

Each rule is compared with the other games (how much more often it happens than the odds said, minus
the same for all other matches), so a general miscalibration of the Poisson goal model cancels out.

Run:  python scripts/frawley_book.py > data/models/frawley_book.txt   (needs data/work/matches.parquet;
the kickoff charts are built on first use, about 30 s)
"""
import sys
from pathlib import Path
import warnings

import numpy as np
import pandas as pd
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
warnings.filterwarnings("ignore")
from sklearn.linear_model import LogisticRegression
from scipy.stats import poisson
from astrofoot import teamgoals
from astrofoot import sky as skymod
from astrofoot.engines import frawley

S = None
def init():
    global S
    S = dict(np.load(skymod.sky_path("real", 0)))
def work(args):
    idx, eq = args
    rows = []
    for i, e in zip(idx, eq):
        v = frawley.analyse(skymod.rc_at(S, i), draw_possible=True, equal_odds=bool(e))
        nf = sum(1 for t in v.testimonies if t.side == "fav"); nd = len(v.testimonies) - nf
        pf = sum(t.points for t in v.testimonies if t.side == "fav"); pd_ = sum(t.points for t in v.testimonies if t.side != "fav")
        rows.append((i, v.winner, nf, nd, pf, pd_, v.goals_fav, v.goals_dog, v.confidence, bool(v.features.get("late_goal", False))))
    return rows


def main():
    m = pd.read_parquet(Path(__file__).resolve().parents[1] / "data/work/matches.parquet")
    skymod.compute_sky(m, "real", 0, workers=4)
    eq = m.equal_odds.to_numpy()
    parts = np.array_split(np.arange(len(m)), 256)
    with ProcessPoolExecutor(4, initializer=init) as ex:
        rows = [r for ch in ex.map(work, [(p, eq[p]) for p in parts]) for r in ch]
    f = pd.DataFrame(rows, columns=["i", "winner", "n_fav", "n_dog", "pts_fav", "pts_dog", "g_fav", "g_dog", "conf", "late_goal"]).set_index("i")
    d = pd.concat([m.reset_index(drop=True), f.reset_index(drop=True)], axis=1)
    d = d[d.goals_home.notna() & ~d.equal_odds & (d.winner != "disabled")].copy()
    lh, la = teamgoals.rates(d.p_home.to_numpy(), d.p_away.to_numpy())
    fh = d.fav_is_home.to_numpy()
    d["lam_fav"] = np.where(fh, lh, la); d["lam_dog"] = np.where(fh, la, lh)
    d["g_fav_act"] = np.where(fh, d.goals_home, d.goals_away); d["g_dog_act"] = np.where(fh, d.goals_away, d.goals_home)
    d["p_fav_mkt"] = np.where(fh, d.p_home, d.p_away); d["p_dog_mkt"] = np.where(fh, d.p_away, d.p_home)
    d["res"] = np.select([d.g_fav_act > d.g_dog_act, d.g_fav_act == d.g_dog_act], [0, 1], 2)
    d["tot"] = d.goals_home + d.goals_away
    # kickoff crowding: matches in the corpus starting at the same minute
    d["slot_n"] = d.groupby("kickoff_utc").match_id.transform("size")
    lg = lambda p: np.log(np.clip(p, 1e-6, 1 - 1e-6) / (1 - np.clip(p, 1e-6, 1 - 1e-6)))
    TEST = sorted(s for s in d.season.unique() if s >= "2020/21")
    print(f"matches {len(d):,}; test seasons {TEST[0]}..{TEST[-1]}")

    def wf(name, y, base, extra, multi=False):
        """walk-forward: fit on all earlier seasons, test on each season; base-only vs base+frawley"""
        ll_b, ll_x, acc_b, acc_x, n = [], [], [], [], 0
        for s in TEST:
            tr, te = (d.season < s).to_numpy(), (d.season == s).to_numpy()
            if te.sum() == 0: continue
            out = []
            for cols in (base, base + extra):
                X = d[cols].to_numpy(float)
                mdl = LogisticRegression(C=1.0, max_iter=500).fit(X[tr], y[tr])
                P = mdl.predict_proba(X[te]); yt = y[te]
                ll = -np.log(np.clip(P[np.arange(len(yt)), np.searchsorted(mdl.classes_, yt)], 1e-12, 1))
                out.append((ll, (mdl.classes_[P.argmax(1)] == yt)))
            ll_b.append(out[0][0]); ll_x.append(out[1][0]); acc_b.append(out[0][1]); acc_x.append(out[1][1])
        lb, lx = np.concatenate(ll_b), np.concatenate(ll_x); ab, ax = np.concatenate(acc_b), np.concatenate(acc_x)
        diff = lx - lb; rng = np.random.default_rng(0)
        bs = [diff[rng.integers(0, len(diff), len(diff))].mean() for _ in range(400)]
        lo, hi = np.percentile(bs, [2.5, 97.5])
        print(f"{name:42s} n={len(lb):,}  logloss market {lb.mean():.5f} -> +Frawley {lx.mean():.5f}  "
              f"Δ {diff.mean():+.5f} (95% CI {lo:+.5f}..{hi:+.5f})  accuracy {ab.mean():.4f} -> {ax.mean():.4f}")

    d["lg_fav_sc"] = lg(1 - np.exp(-d.lam_fav)); d["lg_dog_sc"] = lg(1 - np.exp(-d.lam_dog))
    d["lg_o25"] = lg(d.p_over25.fillna(pd.Series(1 - poisson.cdf(2, d.lam_fav + d.lam_dog), index=d.index)))
    d["lg_o15"] = lg(1 - poisson.cdf(1, d.lam_fav + d.lam_dog)); d["lg_o35"] = lg(1 - poisson.cdf(3, d.lam_fav + d.lam_dog))
    d["n_tot"] = d.n_fav + d.n_dog; d["pts_tot"] = d.pts_fav + d.pts_dog; d["grid"] = (d.n_tot == 0).astype(float)
    d["fav0"] = (d.n_fav == 0).astype(float); d["dog0"] = (d.n_dog == 0).astype(float)
    d["net"] = d.pts_fav - d.pts_dog; d["lp_fav"] = np.log(d.p_fav_mkt); d["lp_draw"] = np.log(d.p_draw); d["lp_dog"] = np.log(d.p_dog_mkt)
    d["w_fav"] = (d.winner == "fav").astype(float); d["w_draw"] = (d.winner == "draw").astype(float)
    d["late"] = d.late_goal.astype(float); d["home"] = d.fav_is_home.astype(float)
    d["solo"] = (d.slot_n <= 2).astype(float); d["net_solo"] = d.net * d["solo"]
    FR_SIDE = ["n_fav", "n_dog", "pts_fav", "pts_dog", "fav0", "dog0", "grid"]
    print("\n== Machine-learned test: does adding Frawley's testimonies beat the odds alone? (negative Δ = better)")
    wf("Result (fav / draw / underdog)", d.res.to_numpy(), ["lp_fav", "lp_draw", "lp_dog", "home"], FR_SIDE + ["w_fav", "w_draw", "net", "late"])
    wf("Favourite scores", (d.g_fav_act > 0).to_numpy().astype(int), ["lg_fav_sc", "home"], FR_SIDE)
    wf("Underdog scores", (d.g_dog_act > 0).to_numpy().astype(int), ["lg_dog_sc", "home"], FR_SIDE)
    wf("Both teams score", ((d.g_fav_act > 0) & (d.g_dog_act > 0)).to_numpy().astype(int), ["lg_fav_sc", "lg_dog_sc"], FR_SIDE)
    for k, L in (("o15", 1), ("o25", 2), ("o35", 3)):
        wf(f"Over {L}.5 goals", (d.tot > L).to_numpy().astype(int), [f"lg_{k}"], ["n_tot", "pts_tot", "grid", "n_fav", "n_dog"])
    wf("Result, only games alone in their slot", d.res.to_numpy(), ["lp_fav", "lp_draw", "lp_dog", "home"], ["net", "net_solo", "solo", "w_fav", "w_draw"])

    print("\n== The book's rules taken literally (all 107k matches; 'expected' = what the odds implied)")
    def rule(lbl, sel, hit, exp):
        s = np.asarray(sel); h, e = np.asarray(hit, float), np.asarray(exp, float)
        lift_in = h[s].mean() - e[s].mean(); lift_out = h[~s].mean() - e[~s].mean()
        se = np.sqrt(h[s].var() / s.sum() + h[~s].var() / (~s).sum())
        print(f"{lbl:60s} n={s.sum():6,}  happened {h[s].mean():.3f} (odds {e[s].mean():.3f})  "
              f"vs other games {h[~s].mean():.3f} (odds {e[~s].mean():.3f})  edge {lift_in-lift_out:+.3f} (z {(lift_in-lift_out)/se:+.1f})")
    rule("No testimony for the favourite -> favourite fails to score", d.n_fav == 0, d.g_fav_act == 0, np.exp(-d.lam_fav))
    rule("No testimony for the underdog -> underdog fails to score", d.n_dog == 0, d.g_dog_act == 0, np.exp(-d.lam_dog))
    rule("Gridlocked chart (no testimony at all) -> 0-0", d.n_tot == 0, d.tot == 0, np.exp(-(d.lam_fav + d.lam_dog)))
    rule("Gridlocked chart -> under 2.5", d.n_tot == 0, d.tot <= 2, poisson.cdf(2, d.lam_fav + d.lam_dog))
    rule("Many testimonies (5+) -> over 2.5", d.n_tot >= 5, d.tot >= 3, 1 - poisson.cdf(2, d.lam_fav + d.lam_dog))
    rule("3+ testimonies for the favourite -> favourite scores 2+", d.n_fav >= 3, d.g_fav_act >= 2, 1 - poisson.cdf(1, d.lam_fav))
    rule("3+ testimonies for the underdog -> underdog scores", d.n_dog >= 3, d.g_dog_act >= 1, 1 - np.exp(-d.lam_dog))
    rule("Balanced chart (equal points, >0) -> draw", (d.pts_fav == d.pts_dog) & (d.pts_tot > 0), d.res == 1, d.p_draw)
    rule("Frawley picks favourite -> favourite wins", d.winner == "fav", d.res == 0, d.p_fav_mkt)
    rule("Frawley picks underdog -> underdog wins", d.winner == "dog", d.res == 2, d.p_dog_mkt)
    rule("Frawley picks draw -> draw", d.winner == "draw", d.res == 1, d.p_draw)
    rule("Strong verdict (confidence high), underdog -> underdog wins", (d.winner == "dog") & (d.conf == "high"), d.res == 2, d.p_dog_mkt)
    rule("Strong verdict (confidence high), favourite -> favourite wins", (d.winner == "fav") & (d.conf == "high"), d.res == 0, d.p_fav_mkt)

    print("\n== Exact score: Frawley's predicted score vs the odds' most likely score")
    sc = d[d.g_fav.notna()]
    fr_hit = ((sc.g_fav == sc.g_fav_act) & (sc.g_dog == sc.g_dog_act)).mean()
    grid = np.arange(7)
    bf = np.array([poisson.pmf(grid, l) for l in sc.lam_fav]); bd = np.array([poisson.pmf(grid, l) for l in sc.lam_dog])
    joint = bf[:, :, None] * bd[:, None, :]; k = joint.reshape(len(sc), -1).argmax(1)
    mk_hit = ((k // 7 == sc.g_fav_act.to_numpy()) & (k % 7 == sc.g_dog_act.to_numpy())).mean()
    p_fr = joint[np.arange(len(sc)), np.clip(sc.g_fav.astype(int), 0, 6), np.clip(sc.g_dog.astype(int), 0, 6)].mean()
    print(f"Frawley exact score right {fr_hit:.3f} (the odds gave his score {p_fr:.3f});  odds' most likely score right {mk_hit:.3f}")
    print("Frawley's most predicted scores:", (sc.g_fav.astype(int).astype(str) + "-" + sc.g_dog.astype(int).astype(str)).value_counts(normalize=True).head(5).round(3).to_dict())

    print("\n== Frawley's own claim: the method works when few games kick off at once, not at Saturday 3pm")
    d["slot_b"] = pd.cut(d.slot_n, [0, 1, 2, 5, 10, 1000], labels=["alone", "2", "3-5", "6-10", "11+"])
    g = d.groupby("slot_b", observed=True)
    print(pd.DataFrame({"n": g.size(), "Frawley right": g.apply(lambda x: ((x.winner == "fav") & (x.res == 0) | (x.winner == "dog") & (x.res == 2) | (x.winner == "draw") & (x.res == 1)).mean()),
                        "odds expected for his pick": g.apply(lambda x: np.select([x.winner == "fav", x.winner == "dog"], [x.p_fav_mkt, x.p_dog_mkt], x.p_draw).mean()),
                        "favourite wins": g.apply(lambda x: (x.res == 0).mean())}).round(3).to_string())


if __name__ == "__main__":
    main()

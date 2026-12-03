"""Engine 2 - Simon Chokoisky, *Gambler's Dharma* (2017). Spec §6.

Sidereal Lahiri + Placidus with cuspal degrees; Krishnamurti ayanamsha for sublords only.
Favourite = Lagna, underdog = 7th. Signed multi-tier point total (+ favourite, - underdog).

Not implemented (no reliable inputs): Gulika (needs sunrise/sunset per venue), Ceres/Chiron
(asteroid ephemeris files not installed), "stolen cusp" adjustments, sandhi/eclipse abstention
and the over/under goal modifiers. They are listed in the verdict caveats so the omission is
visible.
"""
from __future__ import annotations

import re

from .. import ephem
from ..tables import (BENEFICS, CHOK_D1, CHOK_D9, DIG_BALA_HOUSE, INVISIBLE, MALEFICS, NAK_LORD,
                      PADA_SYLLABLES, RULER, STARS, WASAT)
from .common import Verdict, View, sep

FAV_VICTORY = {1, 3, 6, 10, 11}
DOG_VICTORY = {7, 9, 12, 4, 5}
AXIS = {1: 0, 7: 0, 4: 1, 10: 1, 6: 2, 12: 2}
FAV_CUSPS = {1, 10, 6}
# Planets (no outers) used for houses/victory; outers enter only via cuspal strength
CORE = ["Su", "Mo", "Me", "Ve", "Ma", "Ju", "Sa", "Ra", "Ke"]
CUSP_BODIES = CORE + ["Ur", "Ne", "Pl", "Uk"]       # Uk = Upaketu (Sun + 330 deg)
CUSP_EFFECT_D1 = {**CHOK_D1, "Uk": "---"}      # "behaves like a mild malefic on all cusps" (table 4.1)
CUSP_EFFECT_D9 = {**CHOK_D9, "Uk": "-"}
INVIS = INVISIBLE | {"Uk"}


def _exaggerated(v: View, p: str) -> bool:
    full_moon = p == "Mo" and abs(v.moon_phase() - 180) <= 12
    dig = DIG_BALA_HOUSE.get(p) == v.house(p)
    return v.exalted(p) or v.retro(p) or v.own_sign(p) or v.own_nakshatra(p) or dig or full_moon


def _victory_houses(vd: Verdict, v: View):
    for p in CORE:
        h = v.house(p)
        side = "fav" if h in FAV_VICTORY else "dog" if h in DOG_VICTORY else None
        if side is None:
            continue
        if p in MALEFICS:
            strong = v.exalted(p) or v.own_sign(p) or DIG_BALA_HOUSE.get(p) == h
            pts = 2.0 if v.debilitated(p) else 3.0 if strong else 2.5
        elif p in BENEFICS and _exaggerated(v, p):
            pts = 2.0 if v.debilitated(p) else 2.5
        else:
            continue
        vd.add(f"{p} in victory house {h}", side, pts, "chokoisky.victory_house")


def _kartari(vd: Verdict, v: View):
    for axis_house, side, flank in ((1, "fav", (12, 2)), (7, "dog", (6, 8))):
        other = "dog" if side == "fav" else "fav"
        sides = [[p for p in CORE if v.house(p) == h] for h in flank]
        ben = [any(p in BENEFICS for p in s) for s in sides]
        mal = [any(p in MALEFICS for p in s) for s in sides]
        node_only = [bool(s) and all(p in ("Ra", "Ke") for p in s) for s in sides]
        if all(ben):
            # A malefic sharing a flank mars the SKY; Ketu alone does not spoil it; two or more
            # malefics render it useless (ch.4: "Guardian angels ... are fragile creatures").
            spoilers = [p for s in sides for p in s if p in MALEFICS and p != "Ke"]
            if len(spoilers) >= 2:
                continue
            marred = bool(spoilers)
            vd.add(f"Shubha Kartari Yoga around cusp {axis_house}{' (marred by ' + spoilers[0] + ')' if marred else ''}",
                   side, 3.5 if marred else 8.0, "chokoisky.sky")
        elif all(mal) and not any(ben):
            pts = 3.0 if any(node_only) else 6.0
            vd.add(f"Papa Kartari Yoga around cusp {axis_house}", other, pts, "chokoisky.pky")


def _mercury_sign(v: View) -> str:
    ruled = [h for h in range(1, 13) if v.lord(h) == "Me"]
    fav = sum(h in FAV_VICTORY for h in ruled)
    dog = sum(h in DOG_VICTORY for h in ruled)
    return "+" if fav >= dog else "-"


def _effect(code: str, v: View, p: str) -> str:
    if code == "U":
        return "-" if v.retro(p) else "+"
    if code == "N":
        return "+" if v.retro(p) else "-"
    if code == "M":
        return _mercury_sign(v)
    return code


def _cuspal_d1(vd: Verdict, v: View):
    node_axes = set()
    for p in CUSP_BODIES:
        orb = 2.0 if p in INVIS else 2.5
        if v.exalted(p) or v.retro(p):
            orb += 0.5
        for h, ax in AXIS.items():
            d = sep(v.lon[p], v.cusps[h - 1])
            if d > orb:
                continue
            if p in ("Ra", "Ke"):          # Rahu on a cusp and Ketu on its opposite "are taken as one"
                if ax in node_axes:
                    continue
                node_axes.add(ax)
            eff = _effect(CUSP_EFFECT_D1[p][ax], v, p)
            owner = "fav" if h in FAV_CUSPS else "dog"
            side = owner if eff == "+" else ("dog" if owner == "fav" else "fav")
            # Table 6.5: 7-9 points per visible planet, ~7 for invisibles; a planet at the outer
            # edge of its orb "may exert a bit less influence than one in a tighter orb".
            if p in INVIS:
                pts = 7.0 if d < 1.0 else 6.0
            else:
                pts = 9.0 if d < 1.0 else 8.0 if d <= 2.0 else 7.0
            vd.add(f"{p} on D1 cusp {h} ({eff})", side, pts, f"chokoisky.d1_cusp.{p}")


def _cuspal_d9(vd: Verdict, v: View):
    asc9 = float(ephem.d9(v.asc))
    node_hit = False
    for p in CUSP_BODIES:
        x9 = float(ephem.d9(v.lon[p]))
        orb = 2.0 if p in INVIS else 2.5
        for cusp, owner in ((asc9, "fav"), ((asc9 + 180) % 360, "dog")):
            d = sep(x9, cusp)
            if d > orb:
                continue
            if p in ("Ra", "Ke"):          # one node on the 1/7 axis already counts for both
                if node_hit:
                    continue
                node_hit = True
            eff = _effect(CUSP_EFFECT_D9[p], v, p)
            side = owner if eff == "+" else ("dog" if owner == "fav" else "fav")
            pts = (13.0 if p in INVIS else 16.0) * (1.25 if d < 1.0 else 1.0)
            vd.add(f"{p} on D9 {'1st' if owner == 'fav' else '7th'} cusp ({eff})", side, pts,
                   f"chokoisky.d9_cusp.{p}")
            vd.features["d9_cusp_planet"] = True


# Table 5.4 plus the text around it: Sun combos lose (Sun+Saturn, Sun+Jupiter named), Moon combos
# win (except Moon+Saturn, listed as loss), Mars+Saturn and Mars+Jupiter win (tentative).
D9_COMBOS = {
    frozenset(("Su", "Ke")): "-", frozenset(("Ve", "Ke")): "+", frozenset(("Su", "Ju")): "-",
    frozenset(("Mo", "Ra")): "+", frozenset(("Mo", "Sa")): "-", frozenset(("Ve", "Ra")): "-",
    frozenset(("Su", "Sa")): "-", frozenset(("Ma", "Sa")): "+", frozenset(("Ma", "Ju")): "+",
}


def _d9_combos(vd: Verdict, v: View):
    """Navamsha combinations in the D9 1st or 7th sign (no orb needed). Tier 1, 5 points.
    Invisible grahas are ignored except Rahu and Ketu."""
    lag9 = ephem.sign_of(float(ephem.d9(v.asc)))
    for sign, owner in ((lag9, "fav"), ((lag9 + 6) % 12, "dog")):
        there = [p for p in CORE if ephem.sign_of(float(ephem.d9(v.lon[p]))) == sign]
        for i, a in enumerate(there):
            for b in there[i + 1:]:
                eff = D9_COMBOS.get(frozenset((a, b)))
                if eff is None:
                    continue
                side = owner if eff == "+" else ("dog" if owner == "fav" else "fav")
                vd.add(f"D9 combination {a}+{b} in the {'1st' if owner == 'fav' else '7th'} ({eff})",
                       side, 5.0, "chokoisky.d9_combo")


def _first_syllable(name: str) -> str:
    s = name.lower()
    s = s.replace("w", "v").replace("f", "p").replace("z", "j").replace("ph", "p")
    return re.sub(r"[^a-z]", "", s)


def _syllable_match(syl: str, name: str) -> bool:
    """True when the team name starts with the syllable."""
    return _word_match(syl, name)


def _name_hits(syl: str, name: str) -> int:
    """How many words of the team name start with the syllable (ch.7: 'pi' matched both
    Pittsburgh and Pirates and earned the full 18 points)."""
    return sum(_word_match(syl, w) for w in re.split(r"[\s\-]+", name or "") if w)


def _word_match(syl: str, name: str) -> bool:
    n = _first_syllable(name)
    if not n:
        return False
    variants = {syl}
    if syl.endswith("e"):
        variants.add(syl[:-1] + "ai")
    if syl.endswith("o"):
        variants.add(syl[:-1] + "au")
    if syl == "a":     # pure vowels match only a leading vowel
        return n[0] == "a"
    return any(n.startswith(x) for x in variants)


def _nama_pada(vd: Verdict, v: View, fav_name: str, dog_name: str):
    _, pada = ephem.nakshatra(v.mc)
    syl = PADA_SYLLABLES[pada]
    vd.features["mc_syllable"] = syl
    for name, side in ((fav_name, "fav"), (dog_name, "dog")):
        hits = _name_hits(syl, name)
        if hits:
            vd.add(f"Nama pada: MC syllable '{syl}' matches {name}", side, 18.0 if hits > 1 else 16.0,
                   "chokoisky.nama_pada")
    # "Here Comes the Sun": the Sun transiting a team's syllable heightens that team (tier 1-2).
    sun_syl = PADA_SYLLABLES[ephem.nakshatra(v.lon["Su"])[1]]
    for name, side in ((fav_name, "fav"), (dog_name, "dog")):
        if _name_hits(sun_syl, name):
            vd.add(f"Sun on the syllable '{sun_syl}' of {name}", side, 4.0, "chokoisky.sun_syllable")


def _kp_context(kp: View):
    occupants = {h: [] for h in range(1, 13)}
    for p in CORE:
        occupants[kp.house(p)].append(p)
    star = {p: NAK_LORD[ephem.nakshatra(kp.lon[p])[0]] for p in CORE}
    lords = {h: kp.lord(h) for h in range(1, 13)}
    return occupants, star, lords


def _columns(ctx, h: int) -> tuple[set, set, set, set]:
    """KP significators of house h: A cusp-sign lord, B planets in the lord's nakshatra,
    C occupants, D planets in the nakshatras of the occupants."""
    occupants, star, lords = ctx
    a = {lords[h]}
    b = {p for p in CORE if star[p] == lords[h]}
    c = set(occupants[h])
    d = {p for p in CORE if star[p] in occupants[h]}
    return a, b, c, d


def _sublord_score(ctx, sub: str) -> float:
    """Chokoisky's signed significator score of `sub` (ch.6). Both the 1st and the 7th sublord
    are scored on the same scale: houses 1,3,6,10,11 positive, 2 half positive, the rest negative.
    Table 6.3: 4/3/2/1 for columns D/C/B/A; a lone significator gets 4; when only columns A and
    B are filled, A gets 2 and B gets 4."""
    score = 0.0
    for h in range(1, 13):
        weight = 1.0 if h in FAV_VICTORY else 0.5 if h == 2 else -1.0
        a, b, c, d = _columns(ctx, h)
        n_sig = len(a | b | c | d)
        if n_sig == 1:
            pts = 4.0 * (sub in (a | b | c | d))
        elif not c and not d:
            pts = 2.0 * (sub in a) + 4.0 * (sub in b)
        else:
            pts = 1.0 * (sub in a) + 2.0 * (sub in b) + 3.0 * (sub in c) + 4.0 * (sub in d)
        score += weight * pts
    return score


def _sublords(vd: Verdict, rc: dict):
    kp = View(rc, "kp", "placidus")
    sub1 = ephem.kp_sublord(kp.cusps[0])[1]
    sub7 = ephem.kp_sublord(kp.cusps[6])[1]
    ctx = _kp_context(kp)
    s1, s7 = _sublord_score(ctx, sub1), _sublord_score(ctx, sub7)
    # Same planet on both cusps: "count its score as the point differential for the favorite".
    diff = s1 if sub1 == sub7 else s1 - s7
    vd.features["sublord_diff"] = diff
    if abs(diff) > 3:                    # three points or less is "virtually a draw"
        side = "fav" if diff > 0 else "dog"
        vd.add(f"Sublords: cusp 1 {sub1} ({s1:+.1f}) vs cusp 7 {sub7} ({s7:+.1f})", side,
               abs(diff), "chokoisky.sublord")
    # Sublord array: the house each cusp's sublord OCCUPIES; 2nd and 8th neutral.
    subs = [ephem.kp_sublord(c)[1] for c in kp.cusps]
    homes = [kp.house(s) for s in subs]
    if all(h in FAV_VICTORY for h in homes):
        vd.add("Sublord array: all 12 cusp sublords sit in the favourite's victory houses", "fav", 8.0,
               "chokoisky.sublord_array")
    elif all(h in DOG_VICTORY for h in homes):
        vd.add("Sublord array: all 12 cusp sublords sit in the underdog's victory houses", "dog", 8.0,
               "chokoisky.sublord_array")
    else:
        # Mini array: sublords of 1, 7 and 10 (8th counts for the favourite, 2nd for the underdog).
        key = [homes[0], homes[6], homes[9]]
        if all(h in {1, 3, 6, 8, 10, 11} for h in key):
            vd.add("Mini sublord array: sublords of 1, 7, 10 favour the favourite", "fav", 4.0,
                   "chokoisky.sublord_mini_array")
        elif all(h in {2, 4, 5, 7, 9, 12} for h in key):
            vd.add("Mini sublord array: sublords of 1, 7, 10 favour the underdog", "dog", 4.0,
                   "chokoisky.sublord_mini_array")


def _taras(vd: Verdict, v: View):
    hits = {}
    for h in (1, 10, 7, 4):
        side = "fav" if h in (1, 10) else "dog"
        points = [(f"cusp {h}", v.cusps[h - 1], 0)]
        lord = v.lord(h)
        # A lord shared by both sides (L1 = L4 or L7 = L10) counts for the lagna/7th side only.
        shared = (h == 10 and lord == v.lord(7)) or (h == 4 and lord == v.lord(1))
        if not shared:
            points.append((f"lord of {h} ({lord})", v.lon[lord], 1 if h in (1, 7) else 2))
        for label, x, prio in points:
            for star, (pos, pts) in STARS.items():
                d = sep(x, pos)
                if d <= 1.0 and pts != 0:
                    hits.setdefault(star, []).append((d, prio, side, label, pts))
        # Wasat behaves like Saturn on the cusps: good on 4/10, terrible on 1/7.
        if sep(v.cusps[h - 1], WASAT) <= 1.0:
            good = h in (4, 10)
            vd.add(f"cusp {h} on Wasat (Saturn-like)", side if good else ("dog" if side == "fav" else "fav"),
                   7.0, "chokoisky.tara.Wasat")
    for star, hs in hits.items():
        d, _, side, label, pts = min(hs)       # both teams on the same star: the closer one counts
        if pts > 0:
            vd.add(f"{label} on {star}", side, pts, f"chokoisky.tara.{star}")
        else:
            vd.add(f"{label} on {star}", "dog" if side == "fav" else "fav", -pts, f"chokoisky.tara.{star}")


_BRIGHTNESS = ["Ve", "Ju", "Ma", "Me", "Sa"]


def _war(vd: Verdict, v: View):
    fav_l = {v.lord(1), v.lord(10)}
    dog_l = {v.lord(7), v.lord(4)}
    for i, a in enumerate(_BRIGHTNESS):
        for b in _BRIGHTNESS[i + 1:]:
            if sep(v.lon[a], v.lon[b]) > 1.0:
                continue
            loser = b                        # list is ordered brightest first
            if loser in fav_l and loser not in dog_l:
                vd.add(f"Planetary war: {a} defeats favourite's lord {loser}", "dog", 5.0, "chokoisky.war")
            elif loser in dog_l and loser not in fav_l:
                vd.add(f"Planetary war: {a} defeats underdog's lord {loser}", "fav", 5.0, "chokoisky.war")


def analyse(rc: dict, fav_name: str = "", dog_name: str = "", *, draw_possible: bool = True) -> Verdict:
    vd = Verdict("chokoisky", "fav")
    vd.features["d9_cusp_planet"] = False
    v = View(rc, "lahiri", "placidus")
    if rc.get("polar"):
        vd.caveats.append("Venue above the polar circle: Placidus undefined (Porphyry used).")
    vd.caveats.append("Not modelled: Gulika, Ceres, Chiron, stolen-cusp adjustments, sandhi/eclipse "
                      "abstention, over/under goal modifiers.")
    v.lon["Uk"] = (v.lon["Su"] + 330.0) % 360.0      # Upaketu
    v.spd["Uk"] = 1.0
    _victory_houses(vd, v)
    _kartari(vd, v)
    _cuspal_d1(vd, v)
    _cuspal_d9(vd, v)
    _d9_combos(vd, v)
    _nama_pada(vd, v, fav_name, dog_name)
    _sublords(vd, rc)
    _taras(vd, v)
    _war(vd, v)
    total = vd.net
    if abs(total) <= 3 and draw_possible:
        vd.winner = "draw"
    else:
        vd.winner = "fav" if total > 0 else "dog"
    gd = min(round(abs(total) / 3), 5)
    if vd.winner == "draw":
        vd.goals_fav = vd.goals_dog = 1
    else:
        w = max(gd, 1)
        vd.goals_fav, vd.goals_dog = (w, 0) if vd.winner == "fav" else (0, w)
    vd.confidence = "high" if abs(total) > 9 else "medium" if abs(total) >= 5 else "low"
    vd.table = [{"technique": t.key.split(".")[1], "text": t.text,
                 "points": t.points if t.side == "fav" else -t.points} for t in vd.testimonies]
    vd.features.update({"total": total, "sky": any(t.key == "chokoisky.sky" for t in vd.testimonies),
                        "nama_pada": any(t.key == "chokoisky.nama_pada" for t in vd.testimonies)})
    return vd

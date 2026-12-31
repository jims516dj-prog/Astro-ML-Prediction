"""Live track record: pre-registered predictions for real upcoming matches, scored against the market.

  fixtures (with odds) --commit--> ledger/predictions/YYYY-MM-DD.jsonl   (before kickoff, SHA-256 per record)
  results              --settle--> ledger/results.jsonl
  both                 --report--> ledger/track_record.json + ledger/TRACK_RECORD.md

The ledger is plain append-only files meant to be committed to git and pushed before kickoff, so it
survives ephemeral machines and anyone can check that each forecast existed before the match: the
git push time is the timestamp, and the SHA-256 shows the record was not edited afterwards.

Source: football-data.co.uk, the same source (and team naming) as the training data.
"""
from __future__ import annotations

import hashlib
import io
import json
import os
import re
import urllib.request
from zoneinfo import ZoneInfo
from datetime import datetime, timedelta, timezone
from pathlib import Path

import numpy as np
import pandas as pd

from . import geo, models, service
from .config import ROOT, TIMEZONE_OF_SOURCE_TIMES
from . import doublechance, overunder, teamgoals
from .dataset import EUROPEAN, LEAGUE_NAMES, MULTI_CLUB, NO_PRIMARY, devig

LEDGER = Path(os.environ.get("ASTRO_LEDGER", ROOT / "ledger"))
FD = "https://www.football-data.co.uk"
FIXTURE_URLS = [f"{FD}/fixtures.csv", f"{FD}/new_league_fixtures.csv"]
EXTRA_LEAGUES = {"ARG", "AUT", "BRA", "CHN", "DEN", "FIN", "IRL", "JAP", "MEX", "NOR", "POL", "ROM",
                 "RUS", "SUI", "SWE", "USA"}
UA = "astro-football-research/1.0 (track record; contact via repository)"
# The extra-leagues files have no division code, only the country (plus the league's own name)
COUNTRY_DIV = {"Argentina": "ARG", "Austria": "AUT", "Brazil": "BRA", "China": "CHN", "Denmark": "DEN",
               "Finland": "FIN", "Ireland": "IRL", "Japan": "JAP", "Mexico": "MEX", "Norway": "NOR",
               "Poland": "POL", "Romania": "ROM", "Russia": "RUS", "Switzerland": "SUI", "Sweden": "SWE",
               "USA": "USA"}
PRIMARY = "football-data.co.uk"
# top divisions: the only clubs that play in European competitions
TOP_TIER = {"E0", "SC0", "D1", "I1", "SP1", "F1", "N1", "B1", "P1", "T1", "G1"} | EXTRA_LEAGUES
EUROPEAN_VOID_DAYS = 3   # a European tie no secondary source has a result for this long after kickoff
VOID_AFTER_DAYS = 2   # missing from a results file that already runs this many days past the match: void
# Odds preference: Bet365 first, because the model's market baseline was trained on Bet365 odds
ODDS_SETS = [("B365H", "B365D", "B365A"), ("AvgH", "AvgD", "AvgA"), ("PSH", "PSD", "PSA"),
             ("MaxH", "MaxD", "MaxA")]
OU_SETS = [("B365>2.5", "B365<2.5"), ("Avg>2.5", "Avg<2.5"), ("P>2.5", "P<2.5")]
ENGINES = ["market", "engine4", "synthesis", "rao", "chokoisky", "frawley"]


# ----------------------------------------------------------------------------- sources
def fetch_csv(url: str, timeout: float = 30) -> pd.DataFrame:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read()
    return read_csv_bytes(raw)


def read_csv_bytes(raw: bytes) -> pd.DataFrame:
    text = raw.decode("utf-8-sig", errors="replace").replace("\x92", "'")
    df = pd.read_csv(io.StringIO(text), on_bad_lines="skip")
    df.columns = [c.strip() for c in df.columns]
    # the "new leagues" files use different headings
    return df.rename(columns={"Home": "HomeTeam", "Away": "AwayTeam", "HG": "FTHG", "AG": "FTAG",
                              "Res": "FTR", "Country": "Div_country"})


def season_code(kickoff_utc: datetime) -> str:
    y = kickoff_utc.year - (kickoff_utc.month < 7)
    return f"{y % 100:02d}{(y + 1) % 100:02d}"


# football-data.co.uk's own file names where they differ from our division codes
EXTRA_FILE = {"DEN": "DNK", "JAP": "JPN", "SUI": "SWZ"}


def results_url(div: str, kickoff_utc: datetime) -> str:
    if div in EXTRA_LEAGUES:
        return f"{FD}/new/{EXTRA_FILE.get(div, div)}.csv"
    return f"{FD}/mmz4281/{season_code(kickoff_utc)}/{div}.csv"


# ----------------------------------------------------------------------------- parsing
def _kickoff_utc(date: str, time: str) -> datetime | None:
    try:
        d = pd.to_datetime(str(date), dayfirst=True)
        t = str(time) if isinstance(time, str) and ":" in str(time) else None
        if t is None:
            return None                       # no kickoff time -> no chart angles -> skip
        local = pd.Timestamp(f"{d:%Y-%m-%d} {t}").tz_localize(TIMEZONE_OF_SOURCE_TIMES, ambiguous="NaT",
                                                                nonexistent="NaT")
        return None if pd.isna(local) else local.tz_convert("UTC").to_pydatetime()
    except (ValueError, TypeError):
        return None


def match_key(div: str, local_date: str, home: str, away: str) -> str:
    """Same scheme as dataset.build(): sha1(division + YYYY-MM-DD + home + away)[:12]."""
    return hashlib.sha1(f"{div}{local_date}{home}{away}".encode()).hexdigest()[:12]


def _first_set(row, sets):
    for cols in sets:
        if all(c in row.index for c in cols):
            vals = [pd.to_numeric(row[c], errors="coerce") for c in cols]
            if all(np.isfinite(v) and v > 1.0 for v in vals):
                return [float(v) for v in vals], cols[0][:-1]      # "B365H" -> "B365"
    return None, None


def _div(r) -> str:
    d = str(r.get("Div", "") or "").strip()
    if d in LEAGUE_NAMES or d in EXTRA_LEAGUES:
        return d
    return COUNTRY_DIV.get(str(r.get("Div_country", "") or "").strip(), "")


def parse_fixtures(df: pd.DataFrame) -> list[dict]:
    out = []
    for _, r in df.iterrows():
        div = _div(r)
        if not div:
            continue
        ko = _kickoff_utc(r.get("Date"), r.get("Time"))
        home, away = str(r.get("HomeTeam", "")).strip(), str(r.get("AwayTeam", "")).strip()
        odds, book = _first_set(r, ODDS_SETS)
        if ko is None or not home or not away or odds is None:
            continue
        ou, _ = _first_set(r, OU_SETS)
        local_date = pd.Timestamp(ko).tz_convert(TIMEZONE_OF_SOURCE_TIMES).strftime("%Y-%m-%d")
        out.append({"match_key": match_key(div, local_date, home, away), "division": div,
                    "league": LEAGUE_NAMES.get(div, div), "home": home, "away": away,
                    "kickoff_utc": ko.isoformat(), "odds": {"home": odds[0], "draw": odds[1], "away": odds[2]},
                    "odds_source": f"football-data.co.uk {book}",
                    "p_over25": float((1 / ou[0]) / (1 / ou[0] + 1 / ou[1])) if ou else None})
    return out


def latest_dates(df: pd.DataFrame) -> dict[str, str]:
    """Per division, the latest date that has a final score in a results file."""
    out: dict[str, str] = {}
    for _, r in df.iterrows():
        if not np.isfinite(pd.to_numeric(r.get("FTHG"), errors="coerce")):
            continue
        try:
            d = pd.to_datetime(str(r.get("Date")), dayfirst=True).strftime("%Y-%m-%d")
        except (ValueError, TypeError):
            continue
        div = _div(r)
        if div and d > out.get(div, ""):
            out[div] = d
    return out


def parse_results(df: pd.DataFrame) -> dict[str, dict]:
    out = {}
    for _, r in df.iterrows():
        gh, ga = pd.to_numeric(r.get("FTHG"), errors="coerce"), pd.to_numeric(r.get("FTAG"), errors="coerce")
        if not (np.isfinite(gh) and np.isfinite(ga)):
            continue
        div = _div(r)
        try:
            local_date = pd.to_datetime(str(r.get("Date")), dayfirst=True).strftime("%Y-%m-%d")
        except (ValueError, TypeError):
            continue
        home, away = str(r.get("HomeTeam", "")).strip(), str(r.get("AwayTeam", "")).strip()
        out[match_key(div, local_date, home, away)] = {"goals_home": int(gh), "goals_away": int(ga)}
    return out


# ----------------------------------------------------------------------------- ledger io
def _canonical(rec: dict) -> str:
    return json.dumps(rec, sort_keys=True, separators=(",", ":"), default=_jsonable)


def _jsonable(o):
    if isinstance(o, (np.floating, np.integer)):
        return o.item()
    if isinstance(o, np.bool_):
        return bool(o)
    return str(o)


def seal(rec: dict) -> dict:
    body = {k: v for k, v in rec.items() if k != "sha256"}
    return {**body, "sha256": hashlib.sha256(_canonical(body).encode()).hexdigest()}


def verify(rec: dict) -> bool:
    return seal(rec)["sha256"] == rec.get("sha256")


def read_predictions(ledger: Path = LEDGER) -> list[dict]:
    recs = []
    for p in sorted((ledger / "predictions").glob("*.jsonl")):
        recs += [json.loads(line) for line in p.read_text().splitlines() if line.strip()]
    return recs


def read_results(ledger: Path = LEDGER) -> dict[str, dict]:
    p = ledger / "results.jsonl"
    if not p.exists():
        return {}
    rows = [json.loads(line) for line in p.read_text().splitlines() if line.strip()]
    out = {}
    for r in rows:
        if r.get("reinstated"):          # a withdrawal made in error, undone: the forecast is pending again
            out.pop(r["match_key"], None)
        else:
            out[r["match_key"]] = r
    return out


def _append(path: Path, recs: list[dict]):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a") as fh:
        for r in recs:
            fh.write(_canonical(r) + "\n")


# ----------------------------------------------------------------------------- commit
def predict_fixture(fx: dict, now: datetime) -> dict | None:
    # European fixtures carry their ground (found by the fixtures source); league fixtures are resolved here
    loc = (fx["venue_lat"], fx["venue_lon"], fx["venue_source"]) if fx.get("venue_lat") is not None \
        else geo.resolve(fx["home"], fx["division"])
    if loc is None:
        return None
    o = fx["odds"]
    inp = {"team_a": fx["home"], "team_b": fx["away"], "kickoff_utc": fx["kickoff_utc"],
           "lat": loc[0], "lon": loc[1], "odds_a": o["home"], "odds_d": o["draw"], "odds_b": o["away"],
           "home_side": "A", "context": "league", "division": fx["division"], "p_over25": fx["p_over25"]}
    a = service.analyse(inp)
    e4, syn = a["engine4"], a["synthesis"]
    preds = {"market": {"fav": a["market"]["p_fav"], "draw": a["market"]["p_draw"], "dog": a["market"]["p_dog"]},
             "synthesis": {k: syn["probabilities"][k] for k in ("fav", "draw", "dog")}}
    if e4:
        preds["engine4"] = {"fav": e4["p_fav"], "draw": e4["p_draw"], "dog": e4["p_dog"]}
    for k, v in a["verdicts"].items():
        preds[k] = {"winner": v["winner"], "goals_fav": v["goals_fav"], "goals_dog": v["goals_dog"],
                    "net": v["net"], "confidence": v["confidence"]}
    return seal({
        **fx, "venue_lat": loc[0], "venue_lon": loc[1], "venue_source": loc[2],
        "favourite": a["fav"], "underdog": a["dog"], "fav_is_home": a["fav_is_a"],
        "committed_at": now.isoformat(timespec="seconds"),
        "model_version": e4["version"] if e4 else None,
        "engine4_gate_open": bool(e4 and e4["gate"]["engine4_in_synthesis"]),
        "guardrails": a["guardrails"], "predictions": preds,
    })


SAME_GAME_HOURS = 6


ONE_SIDE_HOURS = 2          # one side the same team, the other side spelt differently (or wrongly) by a source

# age, reserve and women's markers: "Rosario Central" and "Rosario Central Reserve" are different teams
_LEVELS = [(re.compile(r"(?i)\b(?:u-?|under[- ]?|sub-?)(\d{2})\b"), lambda m: f"u{m.group(1)}"),
           (re.compile(r"(?i)\b(?:reserves?|res\.?|ii|b|2)$|\b(?:reserves?|res\.)(?=\s|$)"), lambda m: "res"),
           (re.compile(r"(?i)\b(?:women|woman|ladies|femenil|femenino|feminino|f[ée]minine|frauen|femminile|dames|w)\b"
                       r"|\(w\)"), lambda m: "w")]


def team_identity(name: str) -> tuple[str | None, str, frozenset]:
    """(national code or None, name without level markers, level markers) of a team name."""
    from .nations import code_of
    base, level = (name or "").strip(), set()
    for rx, tag in _LEVELS:
        for m in rx.finditer(base):
            level.add(tag(m))
        base = rx.sub(" ", base)
    base = re.sub(r"\s+", " ", base.replace("()", " ")).strip(" .-")
    code = code_of(base)
    if code == "GB":                                  # England, Scotland, Wales, Northern Ireland: four teams
        code = f"GB-{base.lower()}"
    # women's markers are not compared: men's and women's games never share a ledger, and sources differ in
    # whether they write "Spain" or "Spain W" for a women's side
    return code, base, frozenset(level - {"w"})


def same_team(a: str, b: str) -> bool | None:
    """True / False when the names surely are / are not one team; None when only the spelling can tell.
    National sides compare by country code ("South Korea" = "Korea Republic"), and the level must agree."""
    ca, ba, la = team_identity(a)
    cb, bb, lb = team_identity(b)
    if la != lb:
        return False
    if ca and cb:
        return ca == cb
    if bool(ca) != bool(cb):
        return False                    # a country and a club
    return None


def same_game(home1: str, away1: str, ko1: str, home2: str, away2: str, ko2: str, threshold: float = 0.6) -> bool:
    """Two entries are one game. Kickoffs within SAME_GAME_HOURS and both teams the same ("Sheffield United" and
    "Sheffield Utd", "South Korea" and "Korea Republic"), either way round; or kickoffs within ONE_SIDE_HOURS and one
    side surely the same team, since a team does not play two games in two hours (a source that names the wrong
    opponent, such as "Congo Republic" for "Congo DR", still lists that one game). Age, reserve and women's markers
    must agree: "Rosario Central" and "Rosario Central Reserve" are different teams."""
    from .results2 import similarity
    gap = abs((datetime.fromisoformat(ko1) - datetime.fromisoformat(ko2)).total_seconds())
    if gap > SAME_GAME_HOURS * 3600:
        return False

    def same(a, b, th):
        t = same_team(a, b)
        return t if t is not None else similarity(a, b) >= th

    def sure(a, b):                      # one side certainly the same national team (clubs share names:
        return bool(same_team(a, b))     # Nacional of Uruguay and of Madeira)

    straight = same(home1, home2, threshold) and same(away1, away2, threshold)
    swapped = same(home1, away2, threshold) and same(away1, home2, threshold)
    if straight or swapped:
        return True
    if gap <= ONE_SIDE_HOURS * 3600:
        return any(sure(x, y) for x, y in ((home1, home2), (away1, away2), (home1, away2), (away1, home2)))
    return False


SAME_KICKOFF_MINUTES = 15  # one side the same club, the same kickoff and grounds close together: one game
NEAR_KM = 400              # (two sources naming the other side differently: "Sp Lisbon" / "Sporting CP",
# clubs that a source still lists under an old name (lower case → current name)
RENAMED = {"phu dong": "Ninh Binh", "phu dong ninh binh": "Ninh Binh"}
GENERIC = {"united", "city", "town", "athletic", "atletico", "sporting", "real", "club", "county", "rovers",
           "wanderers", "academy", "reserve", "reserves", "youth", "women", "al", "el"}


def same_fixture(a: dict, b: dict) -> bool:
    """same_game, or (records with grounds) kickoffs within SAME_KICKOFF_MINUTES, one side plainly the same club
    in both and the two grounds within NEAR_KM: "Luton Town v Crystal Palace U21" = "Luton Town v Crystal Palace FC
    Reserve", "Sp Lisbon v Estoril" = "Sporting CP v Estoril Praia". The distance keeps apart namesakes in other countries
    (Al Ittihad of Jeddah and of Alexandria)."""
    if same_game(a["home"], a["away"], a["kickoff_utc"], b["home"], b["away"], b["kickoff_utc"]):
        return True
    gap = abs((datetime.fromisoformat(a["kickoff_utc"]) - datetime.fromisoformat(b["kickoff_utc"])).total_seconds())
    if gap > SAME_KICKOFF_MINUTES * 60:
        return False
    try:
        pa, pb = (float(a["venue_lat"]), float(a["venue_lon"])), (float(b["venue_lat"]), float(b["venue_lon"]))
    except (KeyError, TypeError, ValueError):
        return False
    from .venues import km
    if km(pa, pb) > NEAR_KM:
        return False
    from .results2 import _tokens

    def toks(x):
        return _tokens(RENAMED.get(x.strip().lower(), x))

    def distinctive(t):
        return any(len(w) >= 4 and w not in GENERIC for w in t)

    def match(x, y, ox, oy):
        """x / y the same club: the same words (one distinctive), or one's words within the other's when the
        other two names also share a word ("Estoril" / "Estoril Praia" with "Sp Lisbon" / "Sporting CP"; not
        "Dundee" / "Dundee United" with "Kilmarnock" / "Celtic")."""
        if same_team(x, y) is False:
            return False
        tx, ty = toks(x), toks(y)
        if not tx or not ty or not distinctive(tx & ty):
            return False
        if tx == ty:
            return True
        return (tx <= ty or ty <= tx) and bool(toks(ox) & toks(oy))
    h1, a1, h2, a2 = a["home"], a["away"], b["home"], b["away"]
    return (match(h1, h2, a1, a2) or match(a1, a2, h1, h2) or match(h1, a2, a1, h2) or match(a1, h2, h1, a2))


AGE_GROUP = re.compile(r"(?i)\b(?:U-?|Under[- ]?|Sub-?)(\d{2})\b")


def misnamed_youth(rec: dict) -> bool:
    """A youth game sealed under the senior teams' names (the competition names an age group, the teams none)."""
    return bool(AGE_GROUP.search(str(rec.get("league") or ""))) and not any(
        AGE_GROUP.search(rec[s]) for s in ("home", "away"))


def _names(rec: dict) -> tuple[str, str]:
    m = AGE_GROUP.search(str(rec.get("league") or ""))
    if m and misnamed_youth(rec):
        return f"{rec['home']} U{m.group(1)}", f"{rec['away']} U{m.group(1)}"
    return rec["home"], rec["away"]


def duplicates(preds: list[dict], withdrawn: set[str]) -> list[tuple[dict, dict]]:
    """(later, earlier) pairs of active forecasts for one game, across competitions and sources."""
    act = sorted((r for r in preds if r["match_key"] not in withdrawn), key=lambda r: r["committed_at"])
    out, gone = [], set()
    for i, r in enumerate(act):
        for e in act[:i]:
            if e["match_key"] in gone or e["match_key"] == r["match_key"]:
                continue
            ra, ea = dict(r, home=_names(r)[0], away=_names(r)[1]), dict(e, home=_names(e)[0], away=_names(e)[1])
            if same_fixture(ra, ea):
                out.append((r, e))
                gone.add(r["match_key"])
                break
    return out


def withdraw_duplicates(now: datetime, ledger: Path = LEDGER) -> list[str]:
    """Withdraw unsettled forecasts that should not stand, never depending on the result:
    a youth game sealed under the senior teams' names (their ratings and founding days were used), then the
    later of two forecasts for one game (sealed from two sources under different names or codes)."""
    preds = read_predictions(ledger)
    res = read_results(ledger)
    withdrawn = {k for k, v in res.items() if str(v.get("reason", "")).startswith("withdrawn")}
    stamp = now.isoformat(timespec="seconds")
    new, notes = [], []

    def withdraw(rec, why):
        when = "before kickoff" if now < datetime.fromisoformat(rec["kickoff_utc"]) else "after kickoff"
        new.append(seal({"match_key": rec["match_key"], "void": True, "settled_at": stamp, "source": "none",
                         "reason": f"withdrawn {when}: {why}"}))
        withdrawn.add(rec["match_key"])
    for r in preds:
        if r["match_key"] not in res and r["match_key"] not in withdrawn and misnamed_youth(r):
            withdraw(r, f"a youth game ({r.get('league')}) sealed under the senior teams' names, so their ratings "
                        "and founding days were used")
            notes.append(f"{r['home']} v {r['away']} ({r.get('league')}): youth game under senior names")
    for later, earlier in duplicates(preds, withdrawn):
        if later["match_key"] in res:
            continue                                  # already settled: the ledger stays as it is
        withdraw(later, f"duplicate of {earlier['home']} v {earlier['away']} ({earlier.get('league') or earlier['division']}, "
                        f"{earlier['match_key']}), forecast earlier from another source")
        notes.append(f"{later['home']} v {later['away']} ({later['division']}) = {earlier['home']} v {earlier['away']} "
                     f"({earlier['division']})")
    if new:
        _append(ledger / "results.jsonl", new)
    return notes


def commit(fixtures: list[dict], now: datetime, horizon_days: float = 4.0, ledger: Path = LEDGER) -> dict:
    """Seal forecasts for fixtures kicking off within the horizon. A fixture is never sealed twice: not under
    the same key, and not under another spelling from another source or competition code (same_game)."""
    dup = withdraw_duplicates(now, ledger)
    preds = read_predictions(ledger)
    withdrawn = {k for k, v in read_results(ledger).items() if str(v.get("reason", "")).startswith("withdrawn")}
    done = {r["match_key"] for r in preds}
    active = [r for r in preds if r["match_key"] not in withdrawn]
    new, skipped = [], []
    for fx in fixtures:
        ko = datetime.fromisoformat(fx["kickoff_utc"])
        if fx["match_key"] in done or not (now < ko <= now + timedelta(days=horizon_days)):
            continue
        twin = next((r for r in active if same_fixture(fx, r)), None)
        if twin is not None:
            skipped.append(f"{fx['home']} v {fx['away']} ({fx['division']}): already forecast as "
                           f"{twin['home']} v {twin['away']} ({twin['match_key']})")
            continue
        rec = predict_fixture(fx, now)
        if rec is None:
            skipped.append(f"{fx['home']} v {fx['away']} ({fx['division']}): venue unknown")
            continue
        new.append(rec)
        done.add(fx["match_key"])
        active.append(rec)
    if new:
        _append(ledger / "predictions" / f"{now:%Y-%m-%d}.jsonl", new)
    return {"committed": len(new), "skipped": [f"withdrawn as a duplicate: {d}" for d in dup] + skipped}


# ----------------------------------------------------------------------------- settle
def settle(results: dict[str, dict], now: datetime, ledger: Path = LEDGER, source: str = PRIMARY,
           latest: dict[str, str] | None = None) -> int:
    """Append results for forecast matches. A match still missing once its division's results file runs
    VOID_AFTER_DAYS past its date was postponed or abandoned: it is recorded as void (never scored)."""
    settled = read_results(ledger)
    latest = latest or {}
    new = []
    stamp = now.isoformat(timespec="seconds")
    for rec in read_predictions(ledger):
        k = rec["match_key"]
        if k in settled:
            prev, now_r = settled[k], results.get(k)
            # the primary source later confirms, or corrects, a result first taken from a secondary source
            if (now_r and not prev.get("void") and now_r.get("source", source) == source
                    and prev.get("source", source) != source):
                same = (prev["goals_home"], prev["goals_away"]) == (now_r["goals_home"], now_r["goals_away"])
                new.append(seal({"match_key": k, **now_r, "source": source, "settled_at": stamp,
                                 ("confirms" if same else "corrects"): {
                                     "source": prev.get("source"), "goals_home": prev["goals_home"],
                                     "goals_away": prev["goals_away"]}}))
            continue
        if k in results:
            new.append(seal({"match_key": k, "source": source, **results[k], "settled_at": stamp}))
            continue
        ko = datetime.fromisoformat(rec["kickoff_utc"])
        if rec["division"] in NO_PRIMARY:
            if now - ko > timedelta(days=EUROPEAN_VOID_DAYS):
                new.append(seal({"match_key": k, "void": True, "settled_at": stamp, "source": "none",
                                 "reason": f"no result from football-data.org or ESPN within {EUROPEAN_VOID_DAYS} days: "
                                           "postponed, abandoned or not covered"}))
            continue
        day = ko.astimezone(ZoneInfo(TIMEZONE_OF_SOURCE_TIMES)).date()
        last = latest.get(rec["division"])
        if last and datetime.fromisoformat(last).date() >= day + timedelta(days=VOID_AFTER_DAYS):
            new.append(seal({"match_key": k, "void": True, "settled_at": stamp, "source": source,
                             "reason": f"not in the results file, which runs to {last}: postponed or abandoned"}))
    if new:
        _append(ledger / "results.jsonl", new)
    return len(new)


def needed_result_urls(ledger: Path = LEDGER, now: datetime | None = None) -> set[str]:
    now = now or datetime.now(timezone.utc)
    settled = read_results(ledger)
    urls = set()
    for rec in read_predictions(ledger):
        ko = datetime.fromisoformat(rec["kickoff_utc"])
        prev = settled.get(rec["match_key"])
        unconfirmed = prev is not None and not prev.get("void") and prev.get("source", PRIMARY) != PRIMARY
        if rec["division"] in NO_PRIMARY:        # no football-data.co.uk file: secondary sources only
            continue
        if (prev is None or unconfirmed) and ko + timedelta(hours=2) < now:
            urls.add(results_url(rec["division"], ko))
    return urls


# ----------------------------------------------------------------------------- report
def _outcome(rec, res) -> int:
    """0 favourite won, 1 draw, 2 underdog won (90 minutes)."""
    gf, gd = (res["goals_home"], res["goals_away"]) if rec["fav_is_home"] else (res["goals_away"], res["goals_home"])
    return 0 if gf > gd else 1 if gf == gd else 2


def report(ledger: Path = LEDGER) -> dict:
    preds, results = read_predictions(ledger), read_results(ledger)
    rows, integrity = [], {"records": len(preds), "hash_ok": 0, "late": 0}
    for rec in preds:
        integrity["hash_ok"] += verify(rec)
        if rec["committed_at"] >= rec["kickoff_utc"]:
            integrity["late"] += 1
            continue                          # only pre-kickoff predictions count
        if rec["match_key"] in results and not results[rec["match_key"]].get("void"):
            rows.append((rec, _outcome(rec, results[rec["match_key"]])))
    out = {"generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "integrity": integrity,
           "pending": sum(1 for r in preds if r["match_key"] not in results), "settled": len(rows),
           "void": sum(1 for v in results.values() if v.get("void")), "engines": {}}
    if not rows:
        return out
    y = np.array([o for _, o in rows])
    day = np.array([r["kickoff_utc"][:10] for r, _ in rows])
    PM = np.array([[r["predictions"]["market"][k] for k in ("fav", "draw", "dog")] for r, _ in rows])
    label = {"fav": 0, "draw": 1, "dog": 2}
    for eng in ENGINES:
        have = [i for i, (r, _) in enumerate(rows) if eng in r["predictions"]]
        if not have:
            continue
        idx = np.array(have)
        p0 = rows[have[0]][0]["predictions"][eng]
        e = {"n": len(idx)}
        if "fav" in p0:                                   # probabilistic forecast
            P = np.array([[rows[i][0]["predictions"][eng][k] for k in ("fav", "draw", "dog")] for i in idx])
            P = P / P.sum(1, keepdims=True)
            e.update(models.scores(P, y[idx]))
            if eng != "market" and len(idx) >= 30:
                e["delta_rps_vs_market"] = models.block_bootstrap_delta(
                    models.rps(P, y[idx]), models.rps(PM[idx], y[idx]), day[idx])
        else:                                             # categorical verdict
            pick = np.array([label.get(rows[i][0]["predictions"][eng]["winner"], -1) for i in idx])
            ok = pick >= 0
            hit = pick[ok] == y[idx][ok]
            exp = PM[idx][ok][np.arange(ok.sum()), pick[ok]]
            e.update({"n": int(ok.sum()), "accuracy": float(hit.mean()) if ok.any() else None,
                      "market_expected": float(exp.mean()) if ok.any() else None,
                      "lift_pp": float((hit.mean() - exp.mean()) * 100) if ok.any() else None,
                      "lift_se_pp": float(np.sqrt((exp * (1 - exp)).sum()) / max(ok.sum(), 1) * 100) if ok.any() else None})
        out["engines"][eng] = e
    # The living Engine 4 changes version weekly: score each version on its own forecasts
    by_v: dict[str, list[int]] = {}
    for i, (r, _) in enumerate(rows):
        if "engine4" in r["predictions"]:
            by_v.setdefault(r.get("model_version") or "?", []).append(i)
    out["engine4_by_version"] = {}
    for v, idx in sorted(by_v.items()):
        idx = np.array(idx)
        P = np.array([[rows[i][0]["predictions"]["engine4"][k] for k in ("fav", "draw", "dog")] for i in idx])
        P = P / P.sum(1, keepdims=True)
        dv = {"n": len(idx), **models.scores(P, y[idx]),
              "rps_market": float(models.rps(PM[idx], y[idx]).mean())}
        if len(idx) >= 30:
            dv["delta_rps_vs_market"] = models.block_bootstrap_delta(models.rps(P, y[idx]), models.rps(PM[idx], y[idx]), day[idx])
        out["engine4_by_version"][v] = dv
    return out


def write_report(rep: dict, ledger: Path = LEDGER) -> None:
    ledger.mkdir(parents=True, exist_ok=True)
    (ledger / "track_record.json").write_text(json.dumps(rep, indent=1, default=_jsonable))
    L = ["# Live track record", "",
         f"_Updated {rep['generated_at']} · {rep['settled']} settled · {rep['pending']} pending · "
         f"{rep['integrity']['hash_ok']}/{rep['integrity']['records']} records verify · "
         f"{rep['integrity']['late']} excluded as committed after kickoff_", "",
         "Every forecast below was committed to this ledger and pushed to git **before kickoff**. Each record "
         "carries a SHA-256 of its contents. Only these pre-registered forecasts count.", ""]
    if rep["settled"]:
        L += ["## Probabilistic forecasts (lower RPS / log loss is better)", "",
              "| Forecast | n | RPS | Log loss | Accuracy | ΔRPS vs market [95% CI] |", "|---|---|---|---|---|---|"]
        for k in ("market", "engine4", "synthesis"):
            e = rep["engines"].get(k)
            if e:
                d = e.get("delta_rps_vs_market")
                ci = f"{d['delta']:+.5f} [{d['ci95'][0]:+.5f}, {d['ci95'][1]:+.5f}]" if d else "needs n ≥ 30"
                L.append(f"| {k} | {e['n']} | {e['rps']:.4f} | {e['logloss']:.4f} | {100 * e['accuracy']:.1f}% | "
                         f"{'—' if k == 'market' else ci} |")
        L += ["", "## Classical verdicts (hit rate vs what the odds implied for the same picks)", "",
              "| Engine | n | Hit rate | Market expected | Lift (pp) ± 1 SE |", "|---|---|---|---|---|"]
        for k in ("rao", "chokoisky", "frawley"):
            e = rep["engines"].get(k)
            if e and e["n"]:
                L.append(f"| {k} | {e['n']} | {100 * e['accuracy']:.1f}% | {100 * e['market_expected']:.1f}% | "
                         f"{e['lift_pp']:+.1f} ± {e['lift_se_pp']:.1f} |")
    else:
        L.append("No settled matches yet.")
    (ledger / "TRACK_RECORD.md").write_text("\n".join(L) + "\n")


# ----------------------------------------------------------------------------- browsing / top picks
OUTCOMES = ("fav", "draw", "dog")


def join(r: dict, res: dict | None, ou_cal: dict | None = None, ts_cal: dict | None = None) -> dict:
    """One forecast joined with its result: the derived fields every page uses (also for manual games)."""
    void = bool(res and res.get("void"))
    # withdrawn before kickoff (a duplicate or a name mix-up): kept in the ledger, hidden from the lists
    withdrawn = void and str(res.get("reason", "")).startswith("withdrawn")
    void_reason = res.get("reason") if void else None
    if void:
        res = None
    outcome = OUTCOMES[_outcome(r, res)] if res else None
    p = r["predictions"]
    probs = p.get("synthesis") or p["market"]
    pick = max(OUTCOMES, key=lambda k: probs[k])
    agree = sum(1 for e in ("rao", "chokoisky", "frawley") if p.get(e, {}).get("winner") == pick)
    return {"origin": "live", "url": f"/live/match/{r['match_key']}", **r, "result": res, "outcome": outcome,
            "verified": verify(r) if "sha256" in r else True,
            "pre_kickoff": r["committed_at"] < r["kickoff_utc"],
            "status": "void" if void else "settled" if res else "pending",
            "withdrawn": withdrawn, "void_reason": void_reason, "pick": pick, "pick_p": float(probs[pick]), "classical_agree": agree,
            "pick_hit": (outcome == pick) if res else None, **overunder.view(r, res, ou_cal),
            **teamgoals.view(r, res, ts_cal), **doublechance.view(r, res)}


def records(ledger: Path = LEDGER) -> list[dict]:
    """Every sealed forecast joined with its result (if settled), newest kickoff first."""
    results = read_results(ledger)
    ou_cal, ts_cal = overunder.load(), teamgoals.load()
    out = [join(r, results.get(r["match_key"]), ou_cal, ts_cal) for r in read_predictions(ledger)]
    out.sort(key=lambda r: r["kickoff_utc"], reverse=True)
    return out


# market -> (hit, probability, astrology-agreement) fields of records()
PICK_KEYS = {"result": ("pick_hit", "pick_p", "classical_agree"), "goals": ("ou_hit", "ou_pick_p", "ou_agree"),
             "score": ("ts_hit", "ts_pick_p", "ts_agree"), "btts": ("bt_hit", "bt_pick_p", "bt_agree"),
             "bo": ("bo_hit", "bo_pick_p", "bo_agree"),
             "dc": ("dc_hit", "dc_pick_p", "dc_agree"), "o15": ("o15_hit", "o15_pick_p", "o15_agree"),
             "o05": ("o05_hit", "o05_pick_p", "o05_agree"),
             "o35": ("o35_hit", "o35_pick_p", "o35_agree"), "o45": ("o45_hit", "o45_pick_p", "o45_agree"),
             "summary": ("sum_hit", "sum_pick_p", "sum_agree"), "top10": ("sum_hit", "sum_pick_p", "sum_agree"),
             "top5": ("sum_hit", "sum_pick_p", "sum_agree"),
             **{m: (f"{m}_hit", f"{m}_pick_p", f"{m}_agree")
                for m in ("hg05", "hg15", "hg25", "ag05", "ag15", "ag25")}}           # one team's own goals
SUMMARY_MARKETS = ("result", "dc", "o05", "o15", "goals", "o35", "o45", "score", "btts", "bo",
                   "hg05", "hg15", "hg25", "ag05", "ag15", "ag25")
# the Summary tab's markets unless you tick others (under 3.5 / 4.5 would be the likeliest outcome of nearly every
# game, so they are offered, not preselected)
DEFAULT_SUMMARY = ("result", "dc", "o15", "goals", "score", "btts")


def outcome_options(r: dict) -> list[dict]:
    """Every market's predicted outcome for one game: {market, label, p, hit, agree}, most probable first."""
    out = []
    win = {"fav": r.get("favourite"), "dog": r.get("underdog")}
    out.append({"market": "result", "label": "Draw" if r["pick"] == "draw" else f"{win[r['pick']]} win",
                "p": r["pick_p"], "hit": r["pick_hit"], "agree": r["classical_agree"]})
    if r.get("dc_pick"):
        txt = {"1X": f"{r['home']} or draw", "X2": f"{r['away']} or draw", "12": "No draw"}[r["dc_pick"]]
        out.append({"market": "dc", "label": f"{txt} ({r['dc_pick']})", "p": r["dc_pick_p"], "hit": r["dc_hit"],
                    "agree": r["dc_agree"]})
    if r.get("o15_pick"):
        out.append({"market": "o15", "label": f"{r['o15_pick'].capitalize()} 1.5 goals", "p": r["o15_pick_p"],
                    "hit": r["o15_hit"], "agree": r["o15_agree"]})
    if r.get("ou_pick"):
        out.append({"market": "goals", "label": f"{r['ou_pick'].capitalize()} 2.5 goals", "p": r["ou_pick_p"],
                    "hit": r["ou_hit"], "agree": r["ou_agree"]})
    for code, line in (("o05", "0.5"), ("o35", "3.5"), ("o45", "4.5")):
        if r.get(f"{code}_pick"):
            out.append({"market": code, "label": f"{r[code + '_pick'].capitalize()} {line} goals",
                        "p": r[f"{code}_pick_p"], "hit": r[f"{code}_hit"], "agree": r[f"{code}_agree"]})
    for m in ("hg05", "hg15", "hg25", "ag05", "ag15", "ag25"):
        if r.get(f"{m}_pick"):
            out.append({"market": m, "label": f"{r[m + '_team']} {r[m + '_pick']} {r[m + '_line']} goals",
                        "p": r[f"{m}_pick_p"], "hit": r[f"{m}_hit"], "agree": r[f"{m}_agree"]})
    if r.get("ts_pick"):
        out.append({"market": "score", "label": f"{r['ts_team']} to score", "p": r["ts_pick_p"], "hit": r["ts_hit"],
                    "agree": r["ts_agree"]})
    if r.get("bt_pick"):
        out.append({"market": "btts", "label": f"Both teams to score: {r['bt_pick']}", "p": r["bt_pick_p"],
                    "hit": r["bt_hit"], "agree": r["bt_agree"]})
    if r.get("bo_pick"):
        out.append({"market": "bo", "label": "BTTS or over 2.5: " + r["bo_pick"], "p": r["bo_pick_p"],
                    "hit": r["bo_hit"], "agree": r["bo_agree"]})
    return sorted(out, key=lambda o: -o["p"])


def add_summary(recs: list[dict], markets=DEFAULT_SUMMARY) -> list[dict]:
    """Attach each game's single most likely outcome among `markets` (sum_* fields, for the Summary tab)."""
    for r in recs:
        opts = outcome_options(r)
        chosen = [o for o in opts if o["market"] in markets]
        r["sum_options"] = opts
        if chosen:
            b = chosen[0]
            r.update(sum_market=b["market"], sum_label=b["label"], sum_pick_p=b["p"], sum_hit=b["hit"],
                     sum_agree=b["agree"])
        else:
            r.update(sum_market=None, sum_label=None, sum_pick_p=None, sum_hit=None, sum_agree=None)
    return recs


def top_picks(recs: list[dict], per_day: int | None = None, market: str = "result",
              min_p: float = 0.0) -> dict[str, list[dict]]:
    """Per kickoff date (UTC): every forecast match ranked by how probable its predicted outcome is
    (optionally only the first `per_day`, or only picks at least `min_p` likely).

    market "result": the predicted 1X2 result, ranked by the synthesis probability (which equals the
    market while Engine 4's gate is closed). market "goals": over/under 2.5, ranked by the calibrated
    market probability (overunder.py); forecasts without an over/under price are left out. market
    "score": the team likelier to score at least once, home or away (teamgoals.py); "btts": both teams to
    score; "o15": over/under 1.5 (teamgoals.py); "dc": double chance (doublechance.py).
    Only sealed, pre-kickoff probabilities are used, so the picks can be scored honestly afterwards.
    """
    p_key, agree_key = PICK_KEYS[market][1], PICK_KEYS[market][2]
    days: dict[str, list[dict]] = {}
    for r in recs:
        if r["pre_kickoff"] and r.get("status") != "void" and r.get(p_key) is not None and r[p_key] >= min_p:
            days.setdefault(r["kickoff_utc"][:10], []).append(r)
    return {d: sorted(rs, key=lambda r: (-r[p_key], -(r[agree_key] or 0)))[:per_day]
            for d, rs in sorted(days.items(), reverse=True)}


def score_picks(picks: list[dict], market: str = "result") -> dict:
    """Hit rate of settled picks vs the hit rate their probabilities implied."""
    hit_key, p_key = PICK_KEYS[market][0], PICK_KEYS[market][1]
    s = [p for p in picks if p.get(hit_key) is not None and p.get(p_key) is not None]
    if not s:
        return {"n": 0}
    hits = sum(p[hit_key] for p in s)
    exp = sum(p[p_key] for p in s)
    var = sum(p[p_key] * (1 - p[p_key]) for p in s)
    return {"n": len(s), "hits": hits, "hit_rate": hits / len(s), "expected": exp / len(s),
            "se": var ** 0.5 / len(s)}

"""Engine 1 - Dr Ravi Rao, *Sports Astrology: The Inclusive Methodology* (2017). Spec §5.

Sidereal Lahiri, Whole Sign houses, favourite = Lagna. Rao's 0-3 point judgement is
interpretive; this module makes it explicit and reproducible:

  planet score: exalted / own sign 3 · friend's sign 2 · neutral 1 · enemy / debilitated 0,
                then +1 per benefic and -1 per malefic conjoining or aspecting it (clipped 0..3)
  house score : no influence 1 · benefic-only 2 · Jupiter/strong benefic occupant 3 ·
                malefic-only 0 · mixed 1. A house lord occupying or aspecting its own house
                "does not harm the house" (worked examples), and Mars, the significator of
                football, strengthens a Game house (5th / 11th) rather than afflicting it.
  planetary influence: three rows as in Rao's summary tables, scored on the 0/1/2 scale
                (enemy / neutral / friend) from the date's or day's planet's point of view:
                jersey number vs match date (+1 for 9/7, +0.5 for 3/5/1, -1 for 8/4/2),
                day of week vs jersey number, day of week vs jersey colour.

Nations' charts (step 2) run only when founding charts are supplied; Planetary Influence
(step 3) runs only when captain/jersey data is supplied. Skips are reported as caveats.
"""
from __future__ import annotations

from datetime import datetime

from .. import ephem
from ..tables import (BENEFICS, GRAHA_DRISHTI, JERSEY_COLOR_PLANET, MALEFICS, NUMBER_PLANET,
                      RULER, WEEKDAY_LORD, relation)
from .common import Verdict, View

GRAHAS = ["Su", "Mo", "Ma", "Me", "Ju", "Ve", "Sa", "Ra", "Ke"]
PARAMS = [  # (label, native house(s), rival house(s), doctrine key)
    ("Ascendant", (1,), (7,), "asc"),
    ("Ascendant lord", "L1", "L7", "asc_lord"),
    ("Score", (10,), (4,), "score"),
    ("Game + Coach & Captain", (5, 3), (11, 9), "game_coach"),
    ("Fans & Odds", (2,), (8,), "fans"),
    ("Penalties", (12,), (6,), "penalties"),
]


def _nature(v: View, p: str) -> str:
    if p == "Mo":
        return "benefic" if v.moon_phase() < 180 else "malefic"     # waxing / waning
    return "benefic" if p in BENEFICS else "malefic"


def _aspected_houses(v: View, p: str) -> set[int]:
    h = v.house(p)
    return {(h - 1 + k - 1) % 12 + 1 for k in GRAHA_DRISHTI.get(p, (7,))}


GAME_HOUSES = (5, 11)       # native and rival Game
SPORT_PLANET = "Ma"          # "Football is a game played with the legs, hence Mars" (p.38)


def _influences(v: View, house: int, exclude: str | None = None):
    ben, mal = [], []
    lord = RULER[v.cusp_sign(house)]
    for p in GRAHAS:
        if p == exclude:
            continue
        if v.house(p) == house or house in _aspected_houses(v, p):
            if _nature(v, p) == "benefic":
                ben.append(p)
            elif p == lord:
                continue                       # a house lord does not harm its own house
            elif p == SPORT_PLANET and house in GAME_HOUSES:
                ben.append(p)                  # the sport's significator energises the Game house
            else:
                mal.append(p)
    return ben, mal


def _planet_score(v: View, p: str) -> int:
    if v.exalted(p) or v.own_sign(p):
        s = 3
    elif v.debilitated(p):
        s = 0
    else:
        s = {"friend": 2, "neutral": 1, "enemy": 0}[relation(p, RULER[v.sign(p)])]
    ben, mal = _influences(v, v.house(p), exclude=p)
    return max(0, min(3, s + len(ben) - len(mal)))


def _house_score(v: View, h: int) -> int:
    ben, mal = _influences(v, h)
    occ = [p for p in GRAHAS if v.house(p) == h]
    strong = any(p == "Ju" or (p in ben and (v.exalted(p) or v.own_sign(p))) for p in occ)
    if ben and not mal:
        return 3 if strong else 2
    if mal and not ben:
        return 0
    return 1


def _nation_points(v: View, natal: View, use_asc: bool) -> tuple[int, int | None, bool | None]:
    """Transpose the team chart's Moon (and Ascendant, when the founding time is known) onto the
    match chart. Returns (moon points, asc points or None, saturn-on-8th or None)."""
    def points(x):
        h = ephem.house_of(x, v.cusps)
        ben, mal = _influences(v, h)
        heavy = [p for p in mal if p in ("Sa", "Ma")]
        return min(3, 0 if heavy and "Ju" not in ben else 2 if ben and not mal else 1 + ("Ju" in ben))
    moon = points(natal.lon["Mo"])
    if not use_asc:
        return moon, None, None
    # transit Saturn's house in the team chart, and the houses its 3/7/10 drishti reaches
    sat_house = ephem.house_of(v.lon["Sa"], natal.cusps)
    saturn8 = 8 in {(sat_house - 1 + k - 1) % 12 + 1 for k in (3, 7, 10)} or sat_house == 8
    return moon, points(natal.asc), saturn8


def _digit(n: int) -> int:
    while n > 9:
        n = sum(int(c) for c in str(n))
    return n


_REL_PTS = {"friend": 2, "neutral": 1, "enemy": 0}
_NUMBER_STRENGTH = {9: 1.0, 7: 1.0, 3: 0.5, 5: 0.5, 1: 0.5, 8: -1.0, 4: -1.0, 2: -1.0}


def _influence_rows(jersey: int | None, color: str | None, when: datetime) -> dict[str, tuple]:
    """Rao's three Planetary Influence rows -> {row: (points or None, note)}.
    Relationships are read from the date's / day's planet towards the captain's or colour's planet
    ("Sun, lord of the day, views New Zealand captain's 6 as an enemy")."""
    day_lord = WEEKDAY_LORD[when.weekday()]
    date_planet = NUMBER_PLANET[_digit(when.day)]
    rows: dict[str, tuple] = {}
    if jersey:
        n = _digit(jersey)
        jp = NUMBER_PLANET[n]
        rel_date = relation(date_planet, jp)
        pts = max(0.0, min(3.0, _REL_PTS[rel_date] + _NUMBER_STRENGTH.get(n, 0.0)))
        rows["Jersey number"] = (pts, f"#{jersey} → {n} ({jp}); date {when.day} → {date_planet}, {rel_date}")
        rel_day = relation(day_lord, jp)
        rows["Day of week"] = (_REL_PTS[rel_day], f"{day_lord} views {jp} as {rel_day}")
    if color and color.lower() in JERSEY_COLOR_PLANET:
        cp = JERSEY_COLOR_PLANET[color.lower()]
        r = relation(day_lord, cp)
        rows["Jersey colour"] = (_REL_PTS[r], f"{color} → {cp}; {day_lord} views it as {r}")
    return rows


def analyse(rc: dict, *, draw_possible: bool = True, when: datetime | None = None,
            natal_fav: dict | None = None, natal_dog: dict | None = None,
            captain: dict | None = None) -> Verdict:
    """`captain` = {"fav_jersey", "dog_jersey", "fav_color", "dog_color"} or None."""
    vd = Verdict("rao", "fav")
    v = View(rc, "lahiri", "whole_sign")
    for label, nat, riv, key in PARAMS:
        if nat == "L1":
            pf, pd = _planet_score(v, v.lord(1)), _planet_score(v, v.lord(7))
        else:
            pf = round(sum(_house_score(v, h) for h in nat) / len(nat))
            pd = round(sum(_house_score(v, h) for h in riv) / len(riv))
        vd.table.append({"parameter": label, "fav": pf, "dog": pd})
        vd.score_fav += pf
        vd.score_dog += pd
        if pf != pd:
            vd.add(f"{label}: {pf} vs {pd}", "fav" if pf > pd else "dog", 0, f"rao.{key}")

    if natal_fav and natal_dog:
        nf, nd = View(natal_fav, "lahiri", "whole_sign"), View(natal_dog, "lahiri", "whole_sign")
        # The Ascendant (and the 8th house) exist only when both founding times are known; with a
        # date alone the chart is cast for noon and only the Moon is meaningful.
        use_asc = natal_fav.get("time_known", True) and natal_dog.get("time_known", True)
        mf, af, s8f = _nation_points(v, nf, use_asc)
        md, ad, s8d = _nation_points(v, nd, use_asc)
        rows = [("Nation Moon", mf, md, "nation_moon")]
        if use_asc:
            rows.append(("Nation Ascendant", af, ad, "nation_asc"))
        else:
            vd.caveats.append("Founding time unknown for at least one team: Nations' Charts used the Moon only "
                              "(no Ascendant, no Saturn-on-8th interruption check).")
        for label, pf, pd, key in rows:
            vd.table.append({"parameter": label, "fav": pf, "dog": pd})
            vd.score_fav += pf
            vd.score_dog += pd
            if pf != pd:
                vd.add(f"{label}: {pf} vs {pd}", "fav" if pf > pd else "dog", 0, f"rao.{key}")
        if not use_asc:
            vd.table.append({"parameter": "Nation Ascendant", "fav": None, "dog": None,
                             "notes": "skipped: founding time unknown"})
        for nat, who in ((natal_fav, "favourite"), (natal_dog, "underdog")):
            if nat.get("moon_sign_certain") is False:
                vd.caveats.append(f"The {who}'s founding-day Moon changes sign that day; without a founding "
                                  "time its sign is uncertain.")
        if s8f or s8d:
            vd.caveats.append("Saturn aspects the 8th house of a team chart: interruption risk. "
                              "If the match is interrupted, Rao's method must be set aside.")
            vd.features["saturn_8th"] = True
    else:
        vd.caveats.append("Nations' Charts phase skipped — founding charts not provided for both teams.")

    if captain and when:
        fr = _influence_rows(captain.get("fav_jersey"), captain.get("fav_color"), when)
        dr = _influence_rows(captain.get("dog_jersey"), captain.get("dog_color"), when)
        for label in ("Jersey number", "Day of week", "Jersey colour"):
            if label not in fr or label not in dr:      # a row counts only when both teams have it
                vd.table.append({"parameter": label, "fav": None, "dog": None, "notes": "skipped: data missing"})
                continue
            (fp, fn), (dp, dn) = fr[label], dr[label]
            vd.table.append({"parameter": label, "fav": fp, "dog": dp, "notes": f"fav {fn}; dog {dn}"})
            vd.score_fav += fp
            vd.score_dog += dp
            if fp != dp:
                vd.add(f"{label}: {fp} vs {dp}", "fav" if fp > dp else "dog", 0, "rao.influence")
        vd.features["influence_included"] = True
    else:
        vd.table.append({"parameter": "Planetary influence", "fav": None, "dog": None, "notes": "skipped"})
        vd.caveats.append("Planetary influence layer skipped — captain/jersey data not provided.")
        vd.features["influence_included"] = False

    diff = vd.net
    if diff == 0:
        vd.winner = "draw" if draw_possible else "fav"
    else:
        vd.winner = "fav" if diff > 0 else "dog"
    margin = abs(diff)
    if vd.winner == "draw":
        vd.goals_fav = vd.goals_dog = 1
    else:
        w = 1 if margin <= 3 else 2 if margin < 8 else 3
        lo = 1 if margin <= 3 else 0
        vd.goals_fav, vd.goals_dog = (w + lo, lo) if vd.winner == "fav" else (lo, w + lo)
    vd.confidence = "high" if margin >= 8 else "medium" if margin >= 4 else "low"
    vd.features.update({"point_diff": diff, "saturn_8th": vd.features.get("saturn_8th", False)})
    return vd

"""Rules taken directly from the source books (Chokoisky, Gambler's Dharma 2017; Rao, Sports
Astrology 2017), checked against the books' own worked examples where they give numbers."""
from datetime import datetime, timezone

import pytest

from astrofoot import ephem
from astrofoot.engines import chokoisky as C
from astrofoot.engines import rao as R
from astrofoot.engines.common import Verdict, View
from astrofoot.tables import STARS, relation


def _kp(dt, lat, lon):
    rc = ephem.raw_chart(ephem.jd_utc(dt), lat, lon, with_hours=False)
    kp = View(rc, "kp", "placidus")
    ctx = C._kp_context(kp)
    s1, s7 = ephem.kp_sublord(kp.cusps[0])[1], ephem.kp_sublord(kp.cusps[6])[1]
    return (s1, C._sublord_score(ctx, s1)), (s7, C._sublord_score(ctx, s7))


@pytest.mark.parametrize("dt,lat,lon,book", [
    # Milwaukee v Cincinnati, 13:11:20 EDT 5 Sep 2015 (ch.6): Moon -10 vs Rahu +9
    (datetime(2015, 9, 5, 17, 11, 20, tzinfo=timezone.utc), 39.10, -84.51, (("Mo", -10.0), ("Ra", 9.0))),
    # Chicago White Sox v Kansas City, 13:12:25 CDT 6 Sep 2015 (ch.6): Saturn +10 vs Mercury -2
    (datetime(2015, 9, 6, 18, 12, 25, tzinfo=timezone.utc), 39.10, -94.58, (("Sa", 10.0), ("Me", -2.0))),
])
def test_sublord_scores_match_the_book(dt, lat, lon, book):
    assert _kp(dt, lat, lon) == book


def test_underdog_sublord_is_not_rotated():
    """A 7th sublord signifying the 10th scores positive (book: Rahu +9 favours the underdog)."""
    (_, s1), (_, s7) = _kp(datetime(2015, 9, 5, 17, 11, 20, tzinfo=timezone.utc), 39.10, -84.51)
    assert s7 > 0 and s1 - s7 == -19.0


def test_rao_friendship_table_includes_the_nodes():
    assert relation("Su", "Ra") == "enemy" and relation("Mo", "Ra") == "enemy"
    assert relation("Ma", "Ra") == "enemy"
    assert relation("Me", "Ra") == "friend" and relation("Ve", "Ra") == "friend"
    assert relation("Sa", "Ra") == "friend"
    assert relation("Ju", "Ke") == "friend" and relation("Ju", "Ra") == "neutral"


def test_rao_world_cup_final_day_and_colour_rows():
    """2015 World Cup final, Sunday 29 March: Sun views NZ's 6 (Venus) as enemy, Australia's 5
    (Mercury) as neutral; NZ black (Saturn) is an enemy of the Sun."""
    when = datetime(2015, 3, 29, 14, 0)
    nz = R._influence_rows(42, "black", when)
    au = R._influence_rows(23, "yellow", when)
    assert nz["Day of week"][0] == 0 and au["Day of week"][0] == 1
    assert nz["Jersey colour"][0] == 0
    assert au["Day of week"][0] > nz["Day of week"][0]


def test_algol_is_at_two_degrees_taurus():
    assert STARS["Algol"][0] == 32.0


def test_upaketu_is_scored_as_a_mild_malefic():
    assert C.CUSP_EFFECT_D1["Uk"] == "---" and "Uk" in C.INVIS


def test_d9_combinations_table():
    assert C.D9_COMBOS[frozenset(("Ve", "Ke"))] == "+"
    assert C.D9_COMBOS[frozenset(("Mo", "Sa"))] == "-"
    assert C.D9_COMBOS[frozenset(("Su", "Ju"))] == "-"


def test_name_syllable_counts_every_word():
    assert C._name_hits("pi", "Pittsburgh Pirates") == 2
    assert C._name_hits("ma", "Real Madrid") == 1
    assert C._name_hits("ma", "Arsenal") == 0

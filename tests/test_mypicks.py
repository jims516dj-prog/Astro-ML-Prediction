import numpy as np
from astrofoot import db, mypicks

from test_merged import live_rec


def test_outcomes_cover_every_market_and_sum_sensibly():
    r = live_rec("K", "Alpha", "Beta", "2026-11-09T15:00:00+00:00")
    opts = mypicks.options(r)
    codes = {o["code"] for o in opts}
    assert {"result:home", "result:draw", "result:away", "dc:1X", "o15:over", "hs:yes", "as:no", "btts:yes"} <= codes
    main = [o["p"] for o in opts if o["code"][:2] not in ("hg", "ag")]
    goals = [o["p"] for o in opts if o["code"][:2] in ("hg", "ag")]
    assert len(goals) == 12 and [o["p"] for o in opts] == main + goals      # team goal lines listed last
    assert main == sorted(main, reverse=True) and goals == sorted(goals, reverse=True)
    p = {o["code"]: o["p"] for o in opts}
    assert abs(p["result:home"] + p["result:draw"] + p["result:away"] - 1) < 1e-9
    assert abs(p["btts:yes"] + p["btts:no"] - 1) < 1e-9


def test_won_rules():
    assert mypicks.won("result:home", 2, 1) and not mypicks.won("result:draw", 2, 1)
    assert mypicks.won("dc:X2", 1, 1) and not mypicks.won("dc:12", 0, 0)
    assert mypicks.won("o15:over", 1, 1) and mypicks.won("o25:under", 1, 1)
    assert mypicks.won("hs:no", 0, 3) and mypicks.won("as:yes", 0, 3)
    assert mypicks.won("btts:no", 0, 3) and mypicks.won("btts:yes", 1, 1)


def test_score_ignores_late_and_unsettled_and_all_win():
    picks = [{"p": 0.8, "hit": True, "late": False}, {"p": 0.6, "hit": False, "late": False},
             {"p": 0.9, "hit": True, "late": True}, {"p": 0.7, "hit": None, "late": False}]
    s = mypicks.score(picks)
    assert s["n"] == 2 and s["hits"] == 1 and abs(s["expected"] - 0.7) < 1e-9
    assert abs(mypicks.all_win(picks) - 0.8 * 0.6 * 0.9 * 0.7) < 1e-12


def test_slips_hold_picks_once_per_game_and_a_game_can_be_on_several(tmp_path):
    c = db.connect(tmp_path / "t.sqlite3")
    base = {"kickoff_utc": "2026-11-09T15:00:00+00:00", "home": "A", "away": "B", "label": "A win", "p": 0.5,
            "picked_at": "2026-11-08T10:00:00+00:00"}
    s1, s2 = db.create_slip(c, "2026-11-09"), db.create_slip(c, "2026-11-09")
    assert [x["name"] for x in db.slips(c, "2026-11-09")] == ["Slip 1", "Slip 2"]
    assert db.add_pick(c, s1, "2026-11-09", {**base, "match_key": "k1", "selection": "result:home"})
    assert not db.add_pick(c, s1, "2026-11-09", {**base, "match_key": "k1", "selection": "btts:yes"})   # once per slip
    assert db.add_pick(c, s2, "2026-11-09", {**base, "match_key": "k1", "selection": "btts:yes"})       # other slip: fine
    assert [(p["slip_name"], p["selection"]) for p in db.my_picks(c, "2026-11-09")] == [("Slip 1", "result:home"),
                                                                                       ("Slip 2", "btts:yes")]
    db.rename_slip(c, s2, "Goals slip")
    db.delete_slip(c, s1)
    assert [(x["name"], x["n"]) for x in db.slips(c)] == [("Goals slip", 1)]
    assert db.create_slip(c, "2026-11-09") and db.slips(c)[-1]["name"] == "Slip 1"         # first free number


def test_old_picks_move_into_slip_1(tmp_path):
    import sqlite3
    path = tmp_path / "old.sqlite3"
    old = sqlite3.connect(path)
    old.execute("CREATE TABLE my_picks (match_key TEXT PRIMARY KEY, day TEXT NOT NULL, kickoff_utc TEXT NOT NULL, home TEXT "
                "NOT NULL, away TEXT NOT NULL, league TEXT, selection TEXT NOT NULL, label TEXT NOT NULL, p REAL, "
                "picked_at TEXT NOT NULL, url TEXT)")
    for k, d in (("k1", "2026-11-01"), ("k2", "2026-11-01"), ("k3", "2026-11-02")):
        old.execute("INSERT INTO my_picks VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                    (k, d, d + "T15:00:00+00:00", "A", "B", "E0", "result:home", "A win", 0.5, d + "T09:00:00+00:00", None))
    old.commit()
    old.close()
    c = db.connect(path)
    assert [(x["day"], x["name"], x["n"]) for x in db.slips(c)] == [("2026-11-01", "Slip 1", 2), ("2026-11-02", "Slip 1", 1)]
    assert c.execute("SELECT COUNT(*) FROM my_picks_v1_backup").fetchone()[0] == 3
    assert len(db.my_picks(db.connect(path))) == 3                                       # migration runs once


def test_slip_result():
    from astrofoot.web.app import _slip_summary
    pk = lambda hit, status="settled", late=False: {"hit": hit, "status": status, "late": late, "p": 0.8}   # noqa: E731
    assert _slip_summary([pk(True), pk(True)])["state"] == "won"
    assert _slip_summary([pk(True), pk(None, "pending")])["state"] == "open"
    assert _slip_summary([pk(False), pk(None, "pending")])["state"] == "lost"
    assert _slip_summary([pk(True), pk(None, "void")])["state"] == "won"
    assert _slip_summary([])["state"] == "empty"


def test_astrology_agrees_with_the_chosen_outcome():
    scores = {"rao": (2, 1), "chokoisky": (1, 1), "frawley": None}       # home first; Frawley disabled
    assert mypicks.agree("result:home", scores) == (1, 2)
    assert mypicks.agree("dc:1X", scores) == (2, 2)
    assert mypicks.agree("btts:yes", scores) == (2, 2)
    assert mypicks.agree("o25:over", scores) == (1, 2)
    assert mypicks.agree("as:no", scores) == (0, 2)


def test_edit_changes_or_removes_by_pick(tmp_path):
    c = db.connect(tmp_path / "t.sqlite3")
    base = {"kickoff_utc": "2026-11-09T15:00:00+00:00", "home": "A", "away": "B", "label": "x", "p": 0.5,
            "picked_at": "2026-11-08T10:00:00+00:00"}
    sid = db.create_slip(c, "2026-11-09")
    db.add_pick(c, sid, "2026-11-09", {**base, "match_key": "k1", "selection": "result:home"})
    db.add_pick(c, sid, "2026-11-09", {**base, "match_key": "k2", "selection": "btts:yes"})
    p1, p2 = db.my_picks(c, slip_id=sid)
    db.update_pick(c, p1["id"], "result:draw", "Draw", 0.3, "2026-11-08T11:00:00+00:00")
    db.delete_pick(c, p2["id"])
    assert [(p["match_key"], p["selection"]) for p in db.my_picks(c, "2026-11-09")] == [("k1", "result:draw")]


def test_report_and_csv_show_every_pick_in_full(tmp_path, monkeypatch):
    import csv
    import io

    from fastapi.testclient import TestClient

    from astrofoot.web import app as web
    from test_merged import live_rec

    g = live_rec("K1", "Alpha", "Beta", "2026-11-09T15:00:00+00:00")
    g.update(sha256="ab" * 32, odds={"home": 1.8, "draw": 3.6, "away": 4.4}, odds_source="test book",
             venue_lat=None, venue_lon=None, ts_engine_scores={"rao": (2, 1), "chokoisky": (1, 0), "frawley": None})
    path = tmp_path / "t.sqlite3"
    c = db.connect(path)
    monkeypatch.setattr(web, "con", lambda: db.connect(path))
    monkeypatch.setattr(web, "_all_games", lambda include_withdrawn=False: [g])
    db.add_pick(c, db.create_slip(c, "2026-11-09", "Main slip"), "2026-11-09", {"match_key": "K1", "kickoff_utc": g["kickoff_utc"], "home": "Alpha",
                                        "away": "Beta", "selection": "o15:over", "label": "Over 1.5 goals", "p": 0.74,
                                        "picked_at": "2026-11-09T09:00:00+00:00", "url": g["url"]})
    client = TestClient(web.app)
    html = client.get("/mypicks/report?day=2026-11-09").text
    for text in ("Alpha v Beta", "Over 1.5 goals", "74.0%", "test book", "abababab", "2–1", "Method and caveats", "Main slip"):
        assert text in html, text
    rows = list(csv.DictReader(io.StringIO(client.get("/mypicks/export.csv?day=2026-11-09").text)))
    assert len(rows) == 1 and rows[0]["slip"] == "Main slip" and rows[0]["pick"] == "Over 1.5 goals" and rows[0]["rao_predicted_score_home_first"] == "2-1"
    assert rows[0]["rao_agrees"] == "yes" and rows[0]["astrology_agrees"] == "1" and rows[0]["engines_with_score"] == "2" and rows[0]["picked_after_kickoff"] == "no"


def test_day_labels():
    from datetime import datetime, timedelta, timezone

    from astrofoot.web.app import _day_label
    today = datetime.now(timezone.utc).date()
    assert _day_label(today.isoformat()) == "Today"
    assert _day_label((today - timedelta(days=1)).isoformat()) == "Yesterday"
    assert _day_label((today + timedelta(days=1)).isoformat()) == "Tomorrow"
    other = (today - timedelta(days=5)).isoformat()
    assert _day_label(other) == other and _day_label("not a date") == "not a date"


def test_my_picks_expected_goals_filter(tmp_path, monkeypatch):
    import re

    from fastapi.testclient import TestClient

    from astrofoot.web import app as web
    from test_merged import live_rec
    strong = live_rec("S1", "Strong", "Weak", "2026-11-09T15:00:00+00:00")
    strong["predictions"]["market"] = {"fav": 0.75, "draw": 0.15, "dog": 0.10}
    even = live_rec("S2", "Even", "Match", "2026-11-09T17:00:00+00:00")
    even["predictions"]["market"] = {"fav": 0.38, "draw": 0.30, "dog": 0.32}
    path = tmp_path / "t.sqlite3"
    db.connect(path)
    monkeypatch.setattr(web, "con", lambda: db.connect(path))
    monkeypatch.setattr(web, "_all_games", lambda include_withdrawn=False: [strong, even])
    c = TestClient(web.app)
    games = lambda q: re.findall(r'name="game" value="([^"]+)"', c.get("/mypicks?day=2026-11-09" + q).text)   # noqa: E731
    assert games("") == ["S1", "S2"]
    assert games("&xg=1.5") == ["S1"] and games("&xg=1.5&xg_for=home") == ["S1"] and games("&xg=1.5&xg_for=away") == []
    assert games("&xg=1.5&xg_for=backed") == ["S1"]          # live_rec: all three engines back the favourite
    assert games("&xg=nonsense") == ["S1", "S2"]


def test_engines_filter_rule():
    from astrofoot.web.app import _eng_pass, _xg_keep
    assert _eng_pass({"home": 2, "away": 1}, "2+") and not _eng_pass({"home": 1, "away": 1}, "2+")
    assert _eng_pass({"home": 0, "away": 3}, "=0") and _eng_pass({"home": 0, "away": 3}, "=3")
    assert not _eng_pass({"home": 1, "away": 2}, "=0") and _eng_pass({"home": 1, "away": 2}, "")
    assert _xg_keep("", "either", "=1") == "&eng=%3D1" and _xg_keep("1.5", "home", "bogus") == "&xg=1.5&xg_for=home"


def test_live_record_expected_goals_filter(monkeypatch):
    import re

    from fastapi.testclient import TestClient

    from astrofoot import live
    from astrofoot.web import app as web
    from test_merged import live_rec
    strong = live_rec("S1", "Strong", "Weak", "2026-11-09T15:00:00+00:00")
    strong["predictions"]["market"] = {"fav": 0.75, "draw": 0.15, "dog": 0.10}
    even = live_rec("S2", "Even", "Match", "2026-11-09T17:00:00+00:00")
    even["predictions"]["market"] = {"fav": 0.38, "draw": 0.30, "dog": 0.32}
    for g in (strong, even):
        g.update(sha256="ab" * 32, odds={"home": 2.0, "draw": 3.4, "away": 3.6}, odds_source="test", division="E0")
    monkeypatch.setattr(web, "_all_games", lambda include_withdrawn=False: [live.join(strong, None), live.join(even, None)])
    monkeypatch.setattr(live, "report", lambda *a, **k: None)
    c = TestClient(web.app)
    shown = lambda q: int(re.search(r"\((\d+) shown\)", c.get("/live?" + q).text).group(1))   # noqa: E731
    assert shown("") == 2 and shown("xg=1.5") == 1 and shown("xg=1.5&xg_for=away") == 0 and shown("xg=?") == 2


def test_women_section_has_its_own_slips_and_games(tmp_path, monkeypatch):
    import csv
    import io

    from fastapi.testclient import TestClient

    from astrofoot.web import app as web

    men = live_rec("M1", "Alpha", "Beta", "2026-11-09T15:00:00+00:00")
    women = live_rec("W1", "Gamma Women", "Delta Women", "2026-11-09T18:00:00+00:00")
    women.update(division="W:uefa.wchampions", url="/women/match/W1")
    path = tmp_path / "t.sqlite3"
    monkeypatch.setattr(web, "con", lambda: db.connect(path))
    monkeypatch.setattr(web, "_all_games", lambda include_withdrawn=False: [men])
    monkeypatch.setattr(web, "_women_games", lambda include_withdrawn=False: [women])
    client = TestClient(web.app)
    html = client.get("/mypicks?section=women&day=2026-11-09").text
    assert "Gamma Women" in html and "Alpha v Beta" not in html
    c = db.connect(path)
    (ws,) = db.slips(c, "2026-11-09", "women")
    r = client.post("/mypicks/add", data={"slip": ws["id"], "game": "W1", "sel_W1": "on"}, follow_redirects=False)
    assert "section=women" in r.headers["location"]
    assert [p["home"] for p in db.my_picks(c, section="women")] == ["Gamma Women"]
    men_html = client.get("/mypicks?day=2026-11-09").text            # the men's section: its own slip, no women's picks
    assert "Alpha" in men_html and "Gamma Women" not in men_html.split('id="mine"')[1].split("<h2")[0]
    assert len(db.slips(c, "2026-11-09", "men")) == 1 and db.my_picks(c, section="men") == []
    rows = list(csv.DictReader(io.StringIO(client.get("/mypicks/export.csv").text)))
    assert [(x["section"], x["home"]) for x in rows] == [("Women", "Gamma Women")]


def test_top_picks_women_section(monkeypatch):
    from fastapi.testclient import TestClient

    from astrofoot.web import app as web

    men = live_rec("M1", "Alpha", "Beta", "2026-11-09T15:00:00+00:00")
    women = live_rec("W1", "Gamma Women", "Delta Women", "2026-11-09T18:00:00+00:00")
    women.update(division="W:uefa.wchampions", url="/women/match/W1")
    monkeypatch.setattr(web, "_all_games", lambda include_withdrawn=False: [men])
    monkeypatch.setattr(web, "_women_games", lambda include_withdrawn=False: [women])
    client = TestClient(web.app)
    for market in ("summary", "result", "goals", "score", "btts", "bo", "dc", "o15"):
        html = client.get(f"/top?market={market}&day=2026-11-09&section=women").text
        assert "Women's section" in html and "Alpha v Beta" not in html, market
        assert "market=goals" in html and "section=women" in html                 # tabs keep the section
        if market in ("summary", "result"):
            assert "Gamma Women" in html and "Alpha" in client.get(f"/top?market={market}&day=2026-11-09").text
    assert client.get("/top?market=form&day=2026-11-09&section=women").status_code == 200


def test_live_record_women_section(monkeypatch):
    from fastapi.testclient import TestClient

    from astrofoot.web import app as web

    men = live_rec("M1", "Alpha", "Beta", "2026-11-09T15:00:00+00:00")
    women = live_rec("W1", "Gamma Women", "Delta Women", "2026-11-09T18:00:00+00:00")
    women.update(division="W:uefa.wchampions", url="/women/match/W1")
    for g in (men, women):
        g.update(sha256="ab" * 32, verified=True, committed_at="2026-11-08T10:00:00+00:00")
    monkeypatch.setattr(web, "_all_games", lambda include_withdrawn=False: [men])
    monkeypatch.setattr(web, "_women_games", lambda include_withdrawn=False: [women])
    monkeypatch.setattr(web.live, "report", lambda ledger=None: {"settled": 0, "pending": 1, "void": 0, "engines": {},
                                                                  "integrity": {"hash_ok": 1, "records": 1, "late": 0}})
    client = TestClient(web.app)
    html = client.get("/live?section=women").text
    assert "Gamma Women" in html and "Alpha v Beta" not in html and "Women's section" in html
    assert 'name="section" value="women"' in html                    # the filters keep the section
    men_html = client.get("/live").text
    assert "Alpha v Beta" in men_html and "Gamma Women" not in men_html


def test_dataset_women_section(monkeypatch):
    from fastapi.testclient import TestClient

    from astrofoot.web import app as web

    men = live_rec("M1", "Alpha", "Beta", "2026-11-09T15:00:00+00:00")
    women = live_rec("W1", "Gamma Women", "Delta Women", "2026-11-09T18:00:00+00:00")
    women.update(division="W:uefa.wchampions", url="/women/match/W1", odds={"home": 1.8, "draw": 3.6, "away": 4.4})
    monkeypatch.setattr(web, "_all_games", lambda include_withdrawn=False: [men])
    monkeypatch.setattr(web, "_women_games", lambda include_withdrawn=False: [women])
    client = TestClient(web.app)
    html = client.get("/dataset?section=women").text
    assert "Gamma Women" in html and "Alpha v Beta" not in html and "Research corpus" not in html
    assert 'name="section" value="women"' in html
    assert "Alpha v Beta" in client.get("/dataset").text
    csv_text = client.get("/dataset/women.csv").text
    assert "Gamma Women" in csv_text and "Alpha" not in csv_text


def test_btts_or_over25_market():
    from astrofoot import teamgoals
    # wins on 1-1 (both score) and 3-0 (over 2.5); loses on 0-0, 1-0, 2-0, 0-2
    assert mypicks.won("bo:yes", 1, 1) and mypicks.won("bo:yes", 3, 0)
    assert not any(mypicks.won("bo:yes", h, a) for h, a in ((0, 0), (1, 0), (2, 0), (0, 2)))
    assert mypicks.won("bo:no", 2, 0)
    # the Poisson figure equals 1 - P(0-0, 1-0, 2-0, 0-1, 0-2) computed directly
    from scipy.stats import poisson
    lh, la = 1.4, 1.1
    fail = sum(poisson.pmf(h, lh) * poisson.pmf(a, la) for h, a in ((0, 0), (1, 0), (2, 0), (0, 1), (0, 2)))
    assert abs(float(teamgoals.bo_raw(lh, la)) - (1 - fail)) < 1e-12
    # never below either half on its own
    p = teamgoals.bo_raw(lh, la)
    assert p >= (1 - np.exp(-lh)) * (1 - np.exp(-la)) and p >= teamgoals.poisson_over(lh + la, 2.5)


def test_flex_chances():
    d = mypicks.hits_distribution([0.5, 0.5])
    assert np.allclose(d, [0.25, 0.5, 0.25])
    assert abs(mypicks.flex_win([0.8, 0.7, 0.6], 0) - 0.8 * 0.7 * 0.6) < 1e-12
    # at least 2 of 3: all three, or exactly one loses
    two = 0.8 * 0.7 * 0.6 + 0.2 * 0.7 * 0.6 + 0.8 * 0.3 * 0.6 + 0.8 * 0.7 * 0.4
    assert abs(mypicks.flex_win([0.8, 0.7, 0.6], 1) - two) < 1e-12
    assert mypicks.flex_win([], 1) is None and mypicks.flex_win([0.5], -1) == 0.0
    assert [k for k, _ in mypicks.flex_options(4)] == [0, 1, 2, 3] and mypicks.flex_options(1) == [(0, "every pick must win")]


def test_flexed_slip_result():
    from astrofoot.web.app import _slip_summary
    pk = lambda hit, status="settled": {"hit": hit, "status": status, "late": False, "p": 0.8}   # noqa: E731
    three = [pk(True), pk(False), pk(True)]
    assert _slip_summary(three)["state"] == "lost" and _slip_summary(three, 1)["state"] == "won"
    assert _slip_summary([pk(False), pk(False), pk(True)], 1)["state"] == "lost"
    s = _slip_summary([pk(False), pk(None, "pending"), pk(None, "pending")], 1)
    assert s["state"] == "open" and abs(s["flex_still"] - 0.64) < 1e-12           # both remaining must now win
    assert abs(s["flex_win"] - (0.8 ** 3 + 3 * 0.2 * 0.8 ** 2)) < 1e-12 and s["need"] == 2
    assert _slip_summary([pk(True), pk(True)], 5)["flex"] == 1                    # never more than n-1 misses


def test_set_flex_from_the_page(tmp_path, monkeypatch):
    from fastapi.testclient import TestClient

    from astrofoot.web import app as web
    from test_merged import live_rec
    games = [live_rec(f"F{i}", f"Home{i}", f"Away{i}", f"2026-11-09T1{i}:00:00+00:00") for i in range(3)]
    for g in games:
        g.update(sha256="ab" * 32, odds={"home": 1.8, "draw": 3.6, "away": 4.4}, odds_source="test book",
                 venue_lat=None, venue_lon=None)
    path = tmp_path / "t.sqlite3"
    c = db.connect(path)
    monkeypatch.setattr(web, "con", lambda: db.connect(path))
    monkeypatch.setattr(web, "_all_games", lambda include_withdrawn=False: games)
    sid = db.create_slip(c, "2026-11-09", "Flexy")
    for g in games:
        db.add_pick(c, sid, "2026-11-09", {"match_key": g["match_key"], "kickoff_utc": g["kickoff_utc"], "home": g["home"],
                                           "away": g["away"], "selection": "o15:over", "label": "Over 1.5 goals", "p": 0.7,
                                           "picked_at": "2026-11-09T09:00:00+00:00", "url": g["url"]})
    client = TestClient(web.app)
    html = client.get(f"/mypicks?day=2026-11-09&slip={sid}").text
    assert 'action="/mypicks/slip/flex"' in html and "may miss 2 of 3" in html and "every pick must win" in html
    r = client.post("/mypicks/slip/flex", data={"slip": sid, "flex": "1"}, follow_redirects=False)
    assert r.status_code == 303 and db.get_slip(db.connect(path), sid)["flex"] == 1
    html = client.get(f"/mypicks?day=2026-11-09&slip={sid}").text
    assert "chance at least 2 of 3 win (flex)" in html and "78.4%" in html        # 0.7³ + 3·0.3·0.7² = 0.784
    assert "may miss 1" in client.get("/mypicks/report?day=2026-11-09").text


def test_team_goal_lines():
    assert abs(mypicks.team_over(0.75, 0.5) - 0.75) < 1e-12                       # over 0.5 = to score
    lam = -np.log(0.25)
    assert abs(mypicks.team_over(0.75, 1.5) - (1 - np.exp(-lam) * (1 + lam))) < 1e-12
    assert mypicks.team_over(0.75, 2.5) < mypicks.team_over(0.75, 1.5) < 0.75
    assert mypicks.won("hg:o1.5", 2, 0) and not mypicks.won("hg:u1.5", 2, 0) and mypicks.won("hg:u2.5", 2, 0)
    assert mypicks.won("ag:u0.5", 2, 0) and mypicks.won("ag:o2.5", 1, 3) and not mypicks.won("ag:u2.5", 1, 3)


def test_goal_line_options_on_a_game():
    from test_merged import live_rec
    g = live_rec("G", "Hosts", "Guests", "2026-11-09T15:00:00+00:00")
    if g.get("ts_p_home") is None:
        g.update(ts_p_home=0.8, ts_p_away=0.6)
    codes = {o["code"]: o for o in mypicks.options(g)}
    for mk in ("hg", "ag"):
        for ln in (0.5, 1.5, 2.5):
            o, u = codes[f"{mk}:o{ln}"], codes[f"{mk}:u{ln}"]
            assert abs(o["p"] + u["p"] - 1) < 1e-12
    assert abs(codes["hg:o0.5"]["p"] - g["ts_p_home"]) < 1e-9 and codes["hg:o0.5"]["label"] == "Hosts over 0.5 goals"
    assert codes["ag:u1.5"]["market"] == "Away team goals"


def test_odds_parsing_value_and_slip_odds():
    assert db.clean_odds("2,10") == 2.1 and db.clean_odds(" 1.85 ") == 1.85
    assert db.clean_odds("") is None and db.clean_odds("1") is None and db.clean_odds("abc") is None
    assert abs(mypicks.value(0.6, 2.0) - 0.2) < 1e-12 and mypicks.value(0.6, None) is None
    pk = lambda hit, odds, status="settled": {"hit": hit, "odds": odds, "status": status, "late": False, "p": 0.5}  # noqa: E731
    s = mypicks.odds_summary([pk(True, 2.0), pk(False, 3.0), pk(None, 1.5, "pending")])
    assert abs(s["combined"] - 9.0) < 1e-12 and s["staked"] == 2 and abs(s["profit"] - 0.0) < 1e-12
    assert abs(s["acca_value"] - (0.125 * 9 - 1)) < 1e-12
    s = mypicks.odds_summary([pk(True, 2.0), pk(None, None, "pending")])
    assert s["combined"] is None and s["n_odds"] == 1 and abs(s["profit"] - 1.0) < 1e-12


def test_manual_odds_on_the_page(tmp_path, monkeypatch):
    from fastapi.testclient import TestClient

    from astrofoot.web import app as web
    from test_merged import live_rec
    games = [live_rec(f"F{i}", f"Home{i}", f"Away{i}", f"2026-11-09T1{i}:00:00+00:00") for i in range(2)]
    for g in games:
        g.update(sha256="ab" * 32, odds={"home": 1.8, "draw": 3.6, "away": 4.4}, odds_source="test book",
                 venue_lat=None, venue_lon=None)
    path = tmp_path / "t.sqlite3"
    c = db.connect(path)
    monkeypatch.setattr(web, "con", lambda: db.connect(path))
    monkeypatch.setattr(web, "_all_games", lambda include_withdrawn=False: games)
    sid = db.create_slip(c, "2026-11-09", "Odds slip")
    client = TestClient(web.app)
    html = client.get(f"/mypicks?day=2026-11-09&slip={sid}").text
    assert 'name="odds_F0"' in html and "Home0 over 1.5 goals" in html and "Away1 under 2.5 goals" in html
    client.post("/mypicks/add", data={"slip": sid, "game": ["F0", "F1"], "sel_F0": "on", "out_F0": "hg:o0.5",
                                      "odds_F0": "1,50", "sel_F1": "on", "out_F1": "o15:over"})
    picks = {p["match_key"]: p for p in db.my_picks(db.connect(path), slip_id=sid)}
    assert picks["F0"]["odds"] == 1.5 and picks["F0"]["selection"] == "hg:o0.5" and picks["F1"]["odds"] is None
    a, b = picks["F0"], picks["F1"]
    html = client.get(f"/mypicks?day=2026-11-09&slip={sid}").text
    assert "Odds entered for 1 of 2 picks" in html and 'value="1.50"' in html
    client.post("/mypicks/edit", data={"slip": sid, f"out_{a['id']}": a["selection"], f"odds_{a['id']}": "1.50",
                                       f"out_{b['id']}": b["selection"], f"odds_{b['id']}": "2"})
    html = client.get(f"/mypicks?day=2026-11-09&slip={sid}").text
    assert "Combined odds of Odds slip: <strong>3.00</strong>" in html
    # a new outcome with the old odds left in the box: the odds are cleared
    client.post("/mypicks/edit", data={"slip": sid, f"out_{a['id']}": "hg:o1.5", f"odds_{a['id']}": "1.50",
                                       f"out_{b['id']}": b["selection"], f"odds_{b['id']}": "2"})
    picks = {p["match_key"]: p for p in db.my_picks(db.connect(path), slip_id=sid)}
    assert picks["F0"]["selection"] == "hg:o1.5" and picks["F0"]["odds"] is None and picks["F1"]["odds"] == 2.0
    csv_text = client.get("/mypicks/export.csv?day=2026-11-09").text
    assert "your_odds" in csv_text.splitlines()[0] and ",2.0," in csv_text


def test_top_picks_team_goal_lines(monkeypatch):
    from fastapi.testclient import TestClient

    from astrofoot import live, teamgoals
    from astrofoot.web import app as web

    g = live_rec("M1", "Alpha", "Beta", "2026-11-09T15:00:00+00:00")
    # the fields: likelier side of each line, and scored against the result
    v = teamgoals.view(g, {"goals_home": 2, "goals_away": 0})
    assert abs(v["hg05_p_over"] - v["ts_p_home"]) < 1e-9 and v["hg25_p_over"] < v["hg15_p_over"] < v["hg05_p_over"]
    for m in teamgoals.TEAM_MARKETS:
        assert v[f"{m}_pick_p"] >= 0.5 and v[f"{m}_pick"] in ("over", "under")
    assert v["ag05_hit"] == (v["ag05_pick"] == "under") and v["hg15_hit"] == (v["hg15_pick"] == "over")
    assert v["hg25_hit"] == (v["hg25_pick"] == "under")
    labels = {o["market"]: o["label"] for o in live.outcome_options(g)}
    assert labels["ag25"] == "Beta under 2.5 goals"
    monkeypatch.setattr(web, "_all_games", lambda include_withdrawn=False: [g])
    client = TestClient(web.app)
    html = client.get("/top?market=hg15&day=2026-11-09").text
    assert ">Home team goals</a>" in html and ">Away team goals</a>" in html and "over/under 2.5</a>" in html
    assert "Alpha v Beta" in html and "Home goals 1.5" not in html.split('aria-label="Goal line"')[0]   # one tab per team
    assert "Alpha v Beta" in client.get("/top?market=ag25&day=2026-11-09").text
    html = client.get("/top?market=summary&day=2026-11-09&m=hg05&m=ag25").text
    assert 'value="ag25" checked' in html and "Away goals 2.5" in html
    assert client.get("/top?market=form&day=2026-11-09").status_code == 200


def test_over_under_half_a_goal(monkeypatch):
    from fastapi.testclient import TestClient

    from astrofoot import live, teamgoals
    from astrofoot.web import app as web

    g = live_rec("M1", "Alpha", "Beta", "2026-11-09T15:00:00+00:00")
    v = teamgoals.view(g, {"goals_home": 0, "goals_away": 0})
    assert abs(1 - v["o05_p_over"] - (1 - v["ts_p_home"]) * (1 - v["ts_p_away"])) < 1e-12
    assert v["o05_pick"] == "over" and v["o05_hit"] is False and v["o05_p_over"] > v["o15_p_over"]
    assert mypicks.won("o05:under", 0, 0) and mypicks.won("o05:over", 0, 1) and not mypicks.won("o05:over", 0, 0)
    codes = {o["code"] for o in mypicks.options(g)}
    assert {"o05:over", "o05:under"} <= codes
    assert any(o["market"] == "o05" and o["label"] == "Over 0.5 goals" for o in live.outcome_options(g))
    monkeypatch.setattr(web, "_all_games", lambda include_withdrawn=False: [g])
    client = TestClient(web.app)
    html = client.get("/top?market=o05&day=2026-11-09").text
    assert "over or under 0.5 goals" in html and "Alpha v Beta" in html and "Over 0.5" in html
    html = client.get("/top?market=hg15&day=2026-11-09").text
    assert "5+ goals, or 0–4" not in html and "home team</em> score more than 1.5" in html   # its own description

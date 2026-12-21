from datetime import datetime, timezone

from astrofoot import fixtures_oddspapi as op
from astrofoot import live, results_kickoff as rk

NOW = datetime(2026, 11, 12, 10, 0, tzinfo=timezone.utc)


def book(h, d, a, over=None, under=None):
    p = lambda x: {"players": {"0": {"price": x}}}  # noqa: E731
    m = {"101": {"outcomes": {"101": p(h), "102": p(d), "103": p(a)}}}
    if over:
        m["1010"] = {"outcomes": {"1010": p(over), "1011": p(under)}}
    return {"markets": m}


class Fake:
    def __init__(self, fixtures, odds):
        self.fixtures, self.odds, self.calls = fixtures, odds, 0

    def get(self, path, **kw):
        self.calls += 1
        if path == "/fixtures":
            return self.fixtures
        tids = kw["tournamentIds"].split(",")
        return [{"fixtureId": f["fixtureId"], **self.odds[f["fixtureId"]]} for f in self.fixtures
                if str(f["tournamentId"]) in tids]


def fx(fid, h, a, t="2026-11-12T18:00:00.000Z", cat="International Youth", tour="U21 Friendly Games", status="Pre-Game",
       tid=77):
    return {"fixtureId": fid, "participant1Name": h, "participant2Name": a, "startTime": t, "statusName": status,
            "tournamentId": tid, "tournamentName": tour, "categoryName": cat, "hasOdds": True}


def test_prices_prefer_pinnacle_else_median():
    got = op.prices({"bookmakerOdds": {"a": book(2.0, 3.4, 3.8), "b": book(2.2, 3.2, 3.4, 1.9, 1.9)}})
    assert got[0] == [2.1, 3.3, 3.6] and "median of 2" in got[1] and abs(got[2] - 0.5) < 1e-9
    got = op.prices({"bookmakerOdds": {"a": book(2.0, 3.4, 3.8), "pinnacle": book(1.9, 3.5, 4.2)}})
    assert got[0] == [1.9, 3.5, 4.2] and got[1].endswith("Pinnacle")
    assert op.prices({"bookmakerOdds": {"a": {"markets": {}}}}) is None


def test_extra_fixtures_filters_and_dedupes(tmp_path, monkeypatch):
    monkeypatch.setattr(op, "FILE", tmp_path / "t.json")
    monkeypatch.setattr(op, "USAGE", tmp_path / "u.json")
    monkeypatch.setattr(op, "_FX", {})
    monkeypatch.setattr(op.time, "sleep", lambda s: None)
    fixtures = [fx("f1", "Denmark U21", "Netherlands U21"),
                fx("f2", "SRL Arsenal", "SRL Chelsea", cat="Simulated Reality League", tour="Premier League SRL"),
                fx("f3", "Spain Women", "Italy Women", tour="Women Friendlies", tid=88),
                fx("f4", "Peru", "Bolivia", cat="International", tour="Int. Friendly Games", tid=99),
                fx("f5", "Old", "Game", status="Finished")]
    odds = {f["fixtureId"]: {"bookmakerOdds": {"pinnacle": book(2.0, 3.3, 3.9)}} for f in fixtures}
    primary = [{"match_key": "x", "division": "X:fifa.friendly", "home": "Peru", "away": "Bolivia",
                "kickoff_utc": "2026-11-12T18:00:00+00:00"}]
    local = lambda ko: ko[:10]  # noqa: E731
    got = op.extra_fixtures(primary, NOW, 2, live.match_key, local, [], lambda t, **kw: (55.7, 12.6, "test"),
                            client=Fake(fixtures, odds), log=lambda *a: None, same_game=live.same_game)
    assert [(g["home"], g["division"]) for g in got] == [("Denmark U21", "O:77")]
    assert got[0]["odds"] == {"home": 2.0, "draw": 3.3, "away": 3.9} and got[0]["league"] == "International Youth: U21 Friendly Games"
    women = op.extra_fixtures([], NOW, 2, live.match_key, local, [], lambda t, **kw: (41.9, 12.5, "test"),
                              client=Fake(fixtures, odds), log=lambda *a: None, women=True)
    assert [(g["home"], g["division"]) for g in women] == [("Spain Women", "W:o88")]
    assert op.league_name("O:77") == "International Youth: U21 Friendly Games"


def test_kickoff_results_pair_and_skip_extra_time():
    rows = [{"date": "2026-11-12T18:00:00Z", "status": {"short": "FT"}, "home": {"name": "Denmark U21"},
             "away": {"name": "Netherlands U21"}, "score": {"home": 2, "away": 1}},
            {"date": "2026-11-12T18:00:00Z", "status": {"short": "PEN"}, "home": {"name": "Peru"},
             "away": {"name": "Bolivia"}, "score": {"home": 1, "away": 1}}]
    pending = [{"match_key": "k1", "division": "O:77", "home": "Denmark U21", "away": "Netherlands U21",
                "kickoff_utc": "2026-11-12T18:00:00+00:00"},
               {"match_key": "k2", "division": "O:78", "home": "Peru", "away": "Bolivia",
                "kickoff_utc": "2026-11-12T18:00:00+00:00"}]
    got = rk.match_results(pending, key="k", fetch=lambda d, k: rows, log=lambda *a: None)
    assert got == {"k1": {"goals_home": 2, "goals_away": 1, "source": "kickoffapi.com"}}


def test_new_divisions_are_secondary():
    from astrofoot import dataset
    assert "O:77" in dataset.NO_PRIMARY and "W:o77" in dataset.NO_PRIMARY


def test_ground_falls_back_to_first_team_then_country_city():
    own = lambda n, **kw: (1.0, 2.0, "g") if n == "Rosario Central" else None  # noqa: E731
    assert op.ground({"categoryName": "Argentina"}, "Rosario Central Reserve", "O:1", own) == (1.0, 2.0, "g (first team's ground)")
    lat, lon, src = op.ground({"categoryName": "Egypt"}, "Tanta FC", "O:1", own)
    assert round(lat) == 30 and "Cairo" in src
    assert "Berlin" in op.ground({"categoryName": "Germany Amateur"}, "X", "O:1", None)[2]
    assert "Belfast" in op.ground({"categoryName": "Northern Ireland"}, "X", "O:1", None)[2]
    assert op.ground({"categoryName": "International Clubs"}, "X", "O:1", None) is None


def test_oddspapi_quota_spread_and_429(tmp_path, monkeypatch):
    monkeypatch.setattr(op, "USAGE", tmp_path / "u.json")
    monkeypatch.setattr(op, "_FX", {})
    u = op.usage("2026-11-12")
    assert op.allowance(u, "2026-11-12") == 240 // 19
    u["used"], u["day_used"] = 100, 5
    assert op.allowance(u, "2026-11-12") == 140 // 19 - 5

    class Busy:
        calls = 0

        def get(self, path, **kw):
            self.calls += 1
            raise RuntimeError("HTTP Error 429: Too Many Requests")
    logs = []
    # a plain 429 is a cool-down: this run gives up, the month is not written off
    assert op.extra_fixtures([], NOW, 2, live.match_key, lambda k: k[:10], [], None, client=Busy(), log=logs.append) == []
    assert not op.usage("2026-11-12").get("blocked") and op.allowance(op.usage("2026-11-12"), "2026-11-12") > 0
    assert "trying again next cycle" in logs[-1]

    class Spent(Busy):
        def get(self, path, **kw):
            self.calls += 1
            raise RuntimeError("HTTP Error 429: Too Many Requests Monthly request quota exceeded for your plan")
    op._FX.clear()
    assert op.extra_fixtures([], NOW, 2, live.match_key, lambda k: k[:10], [], None, client=Spent(), log=logs.append) == []
    assert op.usage("2026-11-13")["blocked"] and op.allowance(op.usage("2026-11-13"), "2026-11-13") == 0
    assert op.usage("2026-12-01").get("blocked") is None          # a new month starts afresh


def test_major_youth_tournaments_are_priced_first():
    from astrofoot.fixtures_oddspapi import priority
    assert priority("World: FIFA World Cup U17") and priority("International Youth: UEFA Youth League")
    assert priority("World: UEFA U19 Championship Women") and priority("World: FIFA U-20 World Cup")
    assert priority("International Clubs: AFC Champions League Two") and priority("Asia: Gulf Club Champions League")
    assert not priority("International Youth: U21 Friendly Games") and not priority("England: Premier League")
    assert not priority("International Clubs: UEFA Champions League")


def test_oddspapi_odds_request_retries_after_a_cool_down(tmp_path, monkeypatch):
    monkeypatch.setattr(op, "FILE", tmp_path / "t.json")
    monkeypatch.setattr(op, "USAGE", tmp_path / "u.json")
    monkeypatch.setattr(op, "_FX", {})
    waits = []
    monkeypatch.setattr(op.time, "sleep", waits.append)
    fixtures = [fx("f1", "Denmark U21", "Netherlands U21")]

    class Throttled(Fake):
        busy = 1

        def get(self, path, **kw):
            if path != "/fixtures" and self.busy:
                self.busy -= 1
                self.calls += 1
                raise RuntimeError("HTTP Error 429: Too Many Requests")
            return super().get(path, **kw)
    got = op.extra_fixtures([], NOW, 2, live.match_key, lambda k: k[:10], [], lambda t, **kw: (55.7, 12.6, "test"),
                            client=Throttled(fixtures, {"f1": {"bookmakerOdds": {"pinnacle": book(2.0, 3.3, 3.9)}}}),
                            log=lambda *a: None)
    assert [g["home"] for g in got] == ["Denmark U21"]           # priced on the retry
    assert op.COOL_DOWN in waits and not op.usage("2026-11-12").get("blocked")
    assert op.retry_after(RuntimeError('HTTP Error 429: {"retryMs":281}')) == 0.281


def test_oddspapi_upcoming_status_is_accepted(tmp_path, monkeypatch):
    monkeypatch.setattr(op, "FILE", tmp_path / "t.json")
    monkeypatch.setattr(op, "USAGE", tmp_path / "u.json")
    monkeypatch.setattr(op, "_FX", {})
    monkeypatch.setattr(op.time, "sleep", lambda s: None)
    fixtures = [fx("f1", "Denmark U21", "Netherlands U21", status="Upcoming"), fx("f2", "A", "B", status="Live")]
    odds = {f["fixtureId"]: {"bookmakerOdds": {"pinnacle": book(2.0, 3.3, 3.9)}} for f in fixtures}
    got = op.extra_fixtures([], NOW, 2, live.match_key, lambda k: k[:10], [], lambda t, **kw: (55.7, 12.6, "test"),
                            client=Fake(fixtures, odds), log=lambda *a: None)
    assert [g["home"] for g in got] == ["Denmark U21"]


def test_oddspapi_asks_one_bookmaker_and_reads_flat_answers():
    seen = {}

    class C:
        calls = 0

        def get(self, path, **kw):
            seen.update(kw)
            return [{"fixtureId": "f1", "bookmaker": "pinnacle", **book(2.0, 3.3, 3.9)}]
    got, _ = op.bulk_odds(C(), ["77"])
    assert seen["bookmaker"] == "pinnacle"
    assert op.prices(got["f1"])[0] == [2.0, 3.3, 3.9] and op.prices(got["f1"])[1].endswith("Pinnacle")


def test_oddspapi_stops_on_a_refused_parameter(tmp_path, monkeypatch):
    monkeypatch.setattr(op, "FILE", tmp_path / "t.json")
    monkeypatch.setattr(op, "USAGE", tmp_path / "u.json")
    monkeypatch.setattr(op, "_FX", {})
    monkeypatch.setattr(op.time, "sleep", lambda s: None)
    fixtures = [fx(f"f{i}", f"H{i} U21", f"A{i} U21", tid=i) for i in range(6)]

    class Bad(Fake):
        def get(self, path, **kw):
            if path == "/fixtures":
                return super().get(path, **kw)
            self.calls += 1
            raise RuntimeError('HTTP Error 400: Bad Request {"error":{"code":"INVALID_PARAMETER","message":"bookmaker"}}')
    c = Bad(fixtures, {})
    op.extra_fixtures([], NOW, 2, live.match_key, lambda k: k[:10], [], lambda t, **kw: (55.7, 12.6, "test"),
                      client=c, log=lambda *a: None)
    assert op.usage("2026-11-12")["used"] == 2              # the fixture list and one refused odds request, no more

from datetime import datetime, timezone

from astrofoot import dataset, live
from astrofoot import fixtures_kickoff as kf

NOW = datetime(2026, 12, 21, 16, 0, tzinfo=timezone.utc)


def odds_rows(h, d, a, book="Marathonbet", over=None, under=None):
    rows = [{"betTypeId": 1, "betType": {"id": 1, "name": "Match Winner"}, "bookmaker": {"name": book},
             "values": [{"odd": str(h), "value": "Home"}, {"odd": str(d), "value": "Draw"}, {"odd": str(a), "value": "Away"}]}]
    if over:
        rows.append({"betTypeId": 5, "betType": {"id": 5, "name": "Goals Over/Under"}, "bookmaker": {"name": book},
                     "values": [{"odd": "1.5", "value": "Over 1.5"}, {"odd": str(over), "value": "Over 2.5"},
                                {"odd": str(under), "value": "Under 2.5"}]})
    return rows


def fx(fid, h, a, date="2026-12-22T08:30:00.000Z", league="Liga 1", lid="lg_1", status="NS"):
    return {"id": fid, "date": date, "status": {"short": status}, "league": {"id": lid, "name": league},
            "home": {"name": h}, "away": {"name": a}}


class Fake:
    def __init__(self, fixtures, odds, used=10):
        self.fixtures, self.odds, self.used, self.calls, self.paths = fixtures, odds, used, 0, []

    def get(self, path, **q):
        self.calls += 1
        self.paths.append(path)
        if path == "/account/status":
            return {"data": {"usage": {"daily": {"used": self.used, "limit": 100}, "monthly": {"used": 500, "limit": 3000}}}}
        if path == "/fixtures":
            return {"data": [f for f in self.fixtures if f["date"].startswith(q["date"])], "meta": {"nextCursor": None}}
        if path.startswith("/fixtures/"):
            return {"data": {"content": {"preview": "KickoffAPI's projection for the Liga 1 (Indonesia) match on ..."}}}
        if path == "/odds":
            return {"data": self.odds.get(q["fixture"], [])}
        raise AssertionError(path)


def test_prices_prefer_pinnacle_and_read_over_25():
    o3, book, p = kf.prices(odds_rows(2.0, 3.4, 3.8) + odds_rows(1.9, 3.5, 4.2, book="Pinnacle", over=1.9, under=1.9))
    assert o3 == [1.9, 3.5, 4.2] and book.endswith("Pinnacle") and abs(p - 0.5) < 1e-9
    o3, book, p = kf.prices(odds_rows(2.0, 3.4, 3.8))
    assert o3 == [2.0, 3.4, 3.8] and p is None
    assert kf.prices([]) is None


def test_share_keeps_reserve_and_spreads_over_cycles():
    assert kf.share(100, datetime(2026, 12, 21, 4, tzinfo=timezone.utc)) == (100 - kf.RESERVE) // 4
    assert kf.share(50, datetime(2026, 12, 21, 18, tzinfo=timezone.utc)) == 50 - kf.RESERVE
    assert kf.share(15, NOW) == 0


def test_extra_fixtures_filters_dedupes_and_names(tmp_path, monkeypatch):
    monkeypatch.setattr(kf, "FILE", tmp_path / "l.json")
    monkeypatch.setattr(kf, "STATE", tmp_path / "s.json")
    monkeypatch.setattr(kf, "_FX", {})
    monkeypatch.setattr(kf, "team_country", lambda t: "England" if "Women" in t or "Arsenal" in t else "Indonesia")
    fixtures = [fx("f1", "PSIM Yogyakarta", "Garudayaksa"),
                fx("f2", "Arsenal Women", "Chelsea Women", league="WSL", lid="lg_w"),
                fx("f3", "Peru", "Bolivia", league="Friendlies", lid="lg_f"),
                fx("f4", "Old", "Game", status="FT"),
                fx("f5", "No", "Odds"),
                fx("f6", "Far", "Away", date="2026-12-25T08:30:00.000Z")]
    odds = {"f1": odds_rows(1.89, 3.38, 3.38, over=1.8, under=2.0), "f3": odds_rows(2, 3, 4)}
    primary = [{"match_key": "x", "division": "X:fifa.friendly", "home": "Peru", "away": "Bolivia",
                "kickoff_utc": "2026-12-22T08:30:00+00:00"}]
    c = Fake(fixtures, odds)
    got = kf.extra_fixtures(primary, NOW, 4, live.match_key, lambda ko: ko[:10], [],
                            lambda t, **kw: (-7.8, 110.4, "test"), client=c, log=lambda *a: None,
                            same_game=live.same_game)
    assert [(g["home"], g["division"]) for g in got] == [("PSIM Yogyakarta", "K:lg_1")]
    assert got[0]["odds"] == {"home": 1.89, "draw": 3.38, "away": 3.38} and got[0]["league"] == "Indonesia: Liga 1"
    assert dataset.league_name("K:lg_1") == "Indonesia: Liga 1" and "K:lg_1" in dataset.NO_PRIMARY
    # the game without odds is remembered for the day and not asked again
    c2 = Fake(fixtures, odds)
    kf.extra_fixtures(primary + got, NOW, 4, live.match_key, lambda ko: ko[:10], [],
                      lambda t, **kw: (-7.8, 110.4, "test"), client=c2, log=lambda *a: None, same_game=live.same_game)
    assert "/odds" not in c2.paths and "/fixtures" not in c2.paths      # lists reused within one cycle


def test_women_section_reuses_lists(tmp_path, monkeypatch):
    monkeypatch.setattr(kf, "FILE", tmp_path / "l.json")
    monkeypatch.setattr(kf, "STATE", tmp_path / "s.json")
    monkeypatch.setattr(kf, "_FX", {})
    monkeypatch.setattr(kf, "team_country", lambda t: "England" if "Women" in t or "Arsenal" in t else "Indonesia")
    fixtures = [fx("f1", "PSIM Yogyakarta", "Garudayaksa"),
                fx("f2", "Arsenal Women", "Chelsea Women", league="WSL", lid="lg_w")]
    odds = {f: odds_rows(2.1, 3.3, 3.4) for f in ("f1", "f2")}
    men = kf.extra_fixtures([], NOW, 4, live.match_key, lambda ko: ko[:10], [], lambda t, **kw: (51.5, -0.1, "test"),
                            client=Fake(fixtures, odds), log=lambda *a: None)
    c = Fake(fixtures, odds)
    women = kf.extra_fixtures([], NOW, 4, live.match_key, lambda ko: ko[:10], [], lambda t, **kw: (51.5, -0.1, "test"),
                              client=c, log=lambda *a: None, women=True)
    assert [g["division"] for g in men] == ["K:lg_1"] and [g["division"] for g in women] == ["W:k:lg_w"]
    assert "/fixtures" not in c.paths
    assert dataset.league_name("W:k:lg_w").endswith("WSL") and "W:k:lg_w" in dataset.NO_PRIMARY


def test_quota_kept_for_results(tmp_path, monkeypatch):
    monkeypatch.setattr(kf, "FILE", tmp_path / "l.json")
    monkeypatch.setattr(kf, "STATE", tmp_path / "s.json")
    monkeypatch.setattr(kf, "_FX", {})
    monkeypatch.setattr(kf, "team_country", lambda t: "England" if "Women" in t or "Arsenal" in t else "Indonesia")
    c = Fake([fx("f1", "A", "B")], {}, used=85)
    assert kf.extra_fixtures([], NOW, 4, live.match_key, lambda ko: ko[:10], [], None, client=c, log=lambda *a: None) == []
    assert c.paths == ["/account/status"]


def test_country_fallback_ground():
    loc = kf.ground("PSIM Yogyakarta", "K:lg_1", "Indonesia", lambda *a, **k: None)
    assert loc and "Indonesia" in loc[2]

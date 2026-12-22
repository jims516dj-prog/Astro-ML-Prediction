"""More soccer games, with odds, from KickoffAPI (kickoffapi.com, free "hobby" key KICKOFF_API: 100 requests a day,
3,000 a month, shared with results_kickoff). Lower leagues and smaller countries the other sources do not list.

Per cycle: one quota check (/account/status), the fixture lists of today and tomorrow (/fixtures?date=), then one
odds request per new game (/odds?fixture=), soonest kick-off first, within this cycle's share of what is left of
the day after a reserve for results. KickoffAPI names no venue: the home side's ground is looked up by name, else
the main city of the league's country (TheSportsDB's country for its clubs, cached per league).
Free-plan data carries an attribution: "Contains data from football-data.org, licensed under CC BY 4.0."
Divisions: "K:<league id>" (men), "W:k:<league id>" (women: their own ledger, ledger/women)."""
from __future__ import annotations

import json
import os
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

from . import nations
from .fixtures_oddspapi import FAKE, SIDE, WOMEN_WORDS

API = "https://api.kickoffapi.com/api/v2"
SOURCE = "kickoffapi.com"
MEN, WOMEN = "K:", "W:k:"
MEN_PART = 0.7               # of a cycle's share: the men's run takes this, the women's run (after it) the rest
FILE = Path(__file__).resolve().parents[1] / "ledger" / "kickoff_leagues.json"       # league id → name, country
STATE = Path(__file__).resolve().parents[1] / "ledger" / "kickoff_state.json"       # today's games without odds
RESERVE = 20                 # requests of the day kept for results (results_kickoff: up to 6 a call, men + women)
SLOTS = (5, 11, 17)          # UTC hours of the GitHub cycles; the day's spare quota is shared between them
NEW_LEAGUES = 10             # league countries looked up (TheSportsDB, 2 s each) per cycle
BOOKS = ("Pinnacle", "Marathonbet")     # preferred bookmakers, in order; else the first one with the market
NOT_STARTED = {"NS", "TBD"}


def token() -> str | None:
    return os.environ.get("KICKOFF_API") or None


class Client:
    def __init__(self, key: str):
        self.key, self.calls = key, 0

    def get(self, path: str, **q):
        self.calls += 1
        url = f"{API}{path}" + (f"?{urllib.parse.urlencode(q)}" if q else "")
        req = urllib.request.Request(url, headers={"x-api-key": self.key, "Accept": "application/json",
                                                   "User-Agent": "astro-football-research"})
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            body = e.read()[:300].decode("utf-8", "replace")
            raise RuntimeError(f"HTTP Error {e.code}: {e.reason} {body}") from None


def _load(p: Path) -> dict:
    try:
        return json.loads(p.read_text())
    except (OSError, ValueError):
        return {}


def _save(p: Path, d: dict) -> None:
    try:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(d, indent=0, sort_keys=True, ensure_ascii=False))
    except OSError:
        pass


def leagues() -> dict[str, dict]:
    return _load(FILE)


def league_name(code: str) -> str | None:
    pre = next((p for p in (MEN, WOMEN) if code.startswith(p)), None)
    if pre is None:
        return None
    lg = leagues().get(code[len(pre):])
    if not lg:
        return None
    return f"{lg['country']}: {lg['name']}" if lg.get("country") else lg.get("name")


def share(left: int, now: datetime) -> int:
    """Requests this cycle may spend: what is left of the day after the results reserve, shared between this
    cycle and the GitHub cycles still to come today (a run between slots counts as one of them)."""
    later = sum(1 for h in SLOTS if h > now.hour)
    return max(0, (left - RESERVE) // (later + 1))


def prices(rows: list[dict]) -> tuple[list[float], str, float | None] | None:
    """(home, draw, away) decimal odds, the bookmaker, and P(over 2.5) without the margin, from /odds rows."""
    def by_book(bet_id):
        out = {}
        for o in rows:
            if (o.get("betType") or {}).get("id") == bet_id or o.get("betTypeId") == bet_id:
                out.setdefault((o.get("bookmaker") or {}).get("name") or "?", o.get("values") or [])
        return out

    def val(values, name):
        for v in values:
            if str(v.get("value")).strip().lower() == name.lower():
                try:
                    x = float(v.get("odd"))
                except (TypeError, ValueError):
                    return None
                return x if x > 1 else None
        return None

    wins = by_book(1)
    order = [b for b in BOOKS if b in wins] + [b for b in wins if b not in BOOKS]
    for b in order:
        o3 = [val(wins[b], n) for n in ("Home", "Draw", "Away")]
        if all(o3):
            break
    else:
        return None
    ou = by_book(5)
    p_over = None
    for ob in [b] + [x for x in ou if x != b]:
        o, u = val(ou.get(ob, []), "Over 2.5"), val(ou.get(ob, []), "Under 2.5")
        if o and u:
            p_over = (1 / o) / (1 / o + 1 / u)
            break
    return o3, f"{SOURCE}: {b}", p_over


def team_country(team: str) -> str | None:
    """A club's country as TheSportsDB has it (free public key), or None."""
    names, base = [team], team
    while (b := SIDE.sub("", base).strip()) and b != base:   # "Wigan Athletic U21" → "Wigan Athletic"
        names.append(b)
        base = b
    try:
        from .venues import thesportsdb_team
        for n in reversed(names):                  # the first team's name is the one TheSportsDB knows
            t = thesportsdb_team(n)
            if t and t.get("strCountry"):
                return t["strCountry"]
    except Exception:  # noqa: BLE001
        return None
    return None


def ground(team: str, div: str, country: str | None, venue_of):
    if venue_of:
        names, base = [team], team
        while (b := SIDE.sub("", base).strip()) and b != base:
            names.append(b)
            base = b
        for n in names:
            try:
                loc = venue_of(n, division=div, hint=None)
            except Exception:  # noqa: BLE001
                loc = None
            if loc:
                return loc if n == team else (loc[0], loc[1], f"{loc[2]} (first team's ground)")
    if country:
        c = country.replace("-", " ")
        code = nations.code_of(c)
        got = nations.largest_city(code, nations.HOME_NATION.get(c)) if code else None
        if got:
            return got[0], got[1], f"{c}: {got[2]} (main city; ground unknown)"
    return None


_FX: dict[str, list] = {}       # day → fixture list, shared by the men's and women's runs of one cycle


def day_list(client, day: str) -> list[dict]:
    out, cursor = [], None
    for _ in range(4):
        d = client.get("/fixtures", date=day, **({"cursor": cursor} if cursor else {}))
        out += d.get("data") or []
        cursor = (d.get("meta") or {}).get("nextCursor")
        if not cursor:
            break
    return out


def extra_fixtures(primary: list[dict], now: datetime, horizon_days: float, match_key, local_date, ledger_preds: list[dict],
                   venue_of, client: Client | None = None, log=print, same_game=None, women: bool = False) -> list[dict]:
    """Games with odds no other source lists, in the form of live.parse_fixtures."""
    if client is None:
        if not token():
            log("kickoffapi.com: set KICKOFF_API for lower leagues and smaller countries")
            return []
        client = Client(token())
    try:
        u = (client.get("/account/status").get("data") or {}).get("usage") or {}
        day, month = u.get("daily") or {}, u.get("monthly") or {}
        left = min(int(day.get("limit", 100)) - int(day.get("used", 0)),
                   int(month.get("limit", 3000)) - int(month.get("used", 0)))
    except Exception as e:  # noqa: BLE001
        log(f"kickoffapi.com unavailable: {type(e).__name__}: {e}")
        return []
    budget = share(left, now)
    if not women:
        budget = int(budget * MEN_PART)            # the women's run of the same cycle comes after this one
    today = now.date().isoformat()
    until = now + timedelta(days=min(horizon_days, 2))
    days = sorted({today, (now + timedelta(days=1)).date().isoformat()})
    if budget < 1 + sum(d not in _FX for d in days):    # at least one odds request after the lists
        log(f"kickoffapi.com: quota kept for results ({left} request(s) left today)")
        return []
    fx = []
    for d in days:
        if d in _FX:                               # listed already by the men's run of this cycle
            fx += _FX[d]
            continue
        try:
            got = day_list(client, d)
            _FX[d] = got
            fx += got
        except Exception as e:  # noqa: BLE001
            log(f"kickoffapi.com fixtures {d}: unavailable ({type(e).__name__}: {e})")
    lg = leagues()
    state = _load(STATE)
    no_odds = set(state.get("no_odds", [])) if state.get("day") == today else set()
    have = {f["match_key"] for f in primary} | {r["match_key"] for r in ledger_preds}
    others = list(primary) + list(ledger_preds)
    drop = {"other section": 0, "simulated": 0, "not upcoming": 0, "outside window": 0, "already listed": 0, "no odds earlier": 0}
    cands = []
    for f in fx:
        league = f.get("league") or {}
        h, a = ((f.get("home") or {}).get("name") or "").strip(), ((f.get("away") or {}).get("name") or "").strip()
        text = f"{league.get('name')} {h} {a}"
        if not h or not a or not league.get("id"):
            continue
        if FAKE.search(text):
            drop["simulated"] += 1
            continue
        if bool(WOMEN_WORDS.search(text)) != women:
            drop["other section"] += 1
            continue
        if ((f.get("status") or {}).get("short") or "") not in NOT_STARTED:
            drop["not upcoming"] += 1
            continue
        try:
            ko = datetime.fromisoformat(str(f["date"]).replace("Z", "+00:00"))
        except (KeyError, ValueError):
            continue
        if not (now < ko <= until):
            drop["outside window"] += 1
            continue
        div = (WOMEN if women else MEN) + league["id"]
        key = match_key(div, local_date(ko.isoformat()), h, a)
        if key in have or (same_game and any(same_game(h, a, ko.isoformat(), o["home"], o["away"], o["kickoff_utc"])
                                             for o in others)):
            drop["already listed"] += 1
            continue
        if f.get("id") in no_odds:
            drop["no odds earlier"] += 1
            continue
        cands.append((ko, f, key, div, h, a))
    cands.sort(key=lambda c: c[0])                 # soonest first: later games get another chance next cycle
    budget -= client.calls                        # the quota check and the fixture lists
    looked = done = 0
    out, skipped = [], []
    for ko, f, key, div, h, a in cands:
        if budget <= 0:
            break
        done += 1
        league = f["league"]
        info = lg.setdefault(league["id"], {"name": league.get("name"), "country": None})
        if not info.get("country") and looked < NEW_LEAGUES:
            looked += 1                            # the league's country from TheSportsDB's clubs (free)
            info["country"] = team_country(h) or team_country(a)
            if info["country"]:
                _save(FILE, lg)                    # the ground look-up below reads the league's country
        loc = ground(h, div, info.get("country"), venue_of)
        if not loc:
            skipped.append(f"{h} v {a} ({league.get('name')}): home ground not found")
            continue
        budget -= 1
        try:
            got = prices(client.get("/odds", fixture=f["id"]).get("data") or [])
        except Exception as e:  # noqa: BLE001
            skipped.append(f"{h} v {a}: odds unavailable ({str(e)[:120]})")
            if "429" in str(e):
                break
            continue
        if not got:
            no_odds.add(f["id"])
            continue
        o3, book, p_over = got
        out.append({"match_key": key, "division": div, "league": league_name(div) or league.get("name"),
                    "home": h, "away": a, "kickoff_utc": ko.isoformat(),
                    "odds": {"home": o3[0], "draw": o3[1], "away": o3[2]}, "odds_source": book, "p_over25": p_over,
                    "venue_lat": loc[0], "venue_lon": loc[1], "venue_source": loc[2]})
        others.append(out[-1])
    if lg:
        _save(FILE, lg)
    _save(STATE, {"day": today, "no_odds": sorted(no_odds)})
    for x in out:                                  # league names known only after this run's look-ups
        x["league"] = league_name(x["division"]) or x["league"]
    per: dict[str, int] = {}
    for x in out:
        per[x["league"]] = per.get(x["league"], 0) + 1
    log(f"kickoffapi.com: {len(out)} extra fixture(s) from {len(fx)} listed ({client.calls} request(s) used, "
        f"{left - client.calls} left today; {len(cands) - done} game(s) left for later): "
        + ", ".join(f"{k} {v}" for k, v in sorted(per.items(), key=lambda kv: -kv[1])))
    log("  kickoffapi.com dropped " + ", ".join(f"{k} {v}" for k, v in drop.items()))
    for s_ in skipped[:30]:
        log("  skipped:", s_)
    return out

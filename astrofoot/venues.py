"""Venue -> coordinates (spec §3.2): saved venues, offline stadium/city tables, Wikipedia,
Nominatim, and always a manual override in the form."""
from __future__ import annotations

import json
import re
import urllib.parse
import urllib.request

import pandas as pd

from . import geo
from .config import RAW

UA = "astro-football-research/1.0 (local research instrument)"
DISAMBIG = {"old trafford": "Old Trafford", "camp nou": "Camp Nou", "anfield": "Anfield",
            "wembley": "Wembley Stadium", "san siro": "San Siro"}


def _get(url, timeout=3.0):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode())


def wikipedia(name: str):
    title = DISAMBIG.get(name.lower().strip(), name)
    q = urllib.parse.urlencode({"action": "query", "format": "json", "prop": "coordinates",
                                "titles": title, "redirects": 1})
    data = _get(f"https://en.wikipedia.org/w/api.php?{q}")
    for page in data.get("query", {}).get("pages", {}).values():
        coords = page.get("coordinates") or []
        primary = [c for c in coords if c.get("primary") is not None] or coords
        if primary:
            return float(primary[0]["lat"]), float(primary[0]["lon"]), page.get("title")
    return None


GROUND_WORDS = ("stadium", "stadion", "stadio", "estadio", "estádio", "stade", "arena", "park", "ground", "field",
                "parken", "anfield", "dome", "bowl", "kombëtar", "stadionul", "stadiumi", "štadión", "stadyum")


def wikipedia_ground(club: str):
    """A club's home ground via Wikipedia search ("<club> stadium"): the first hit that has coordinates and
    whose title names a ground. Returns (lat, lon, title) or None."""
    q = urllib.parse.urlencode({"action": "query", "format": "json", "generator": "search", "gsrlimit": 6,
                                "gsrsearch": f"{club} stadium football", "prop": "coordinates", "redirects": 1})
    data = _get(f"https://en.wikipedia.org/w/api.php?{q}", timeout=8.0)
    pages = sorted(data.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 99))
    for page in pages:
        coords = page.get("coordinates") or []
        if coords and any(w in page.get("title", "").lower() for w in GROUND_WORDS):
            return float(coords[0]["lat"]), float(coords[0]["lon"]), page["title"]
    return None


def nominatim_ground(club: str):
    """OpenStreetMap search for the club, accepting only a sports ground (leisure=stadium/pitch/sports_centre)."""
    for query in (f"{club} stadium", club):
        q = urllib.parse.urlencode({"q": query, "format": "json", "limit": 8})
        for hit in _get(f"https://nominatim.openstreetmap.org/search?{q}", timeout=8.0) or []:
            if hit.get("type") in ("stadium", "pitch", "sports_centre") or hit.get("class") == "leisure" and \
                    hit.get("type") == "stadium":
                return float(hit["lat"]), float(hit["lon"]), hit.get("display_name")
    return None


def nominatim_stadium(query: str):
    """OpenStreetMap search for a named ground (e.g. "Hayes Lane, Bromley"), sports grounds only."""
    q = urllib.parse.urlencode({"q": query, "format": "json", "limit": 8})
    for hit in _get(f"https://nominatim.openstreetmap.org/search?{q}", timeout=8.0) or []:
        if hit.get("type") in ("stadium", "pitch", "sports_centre"):
            return float(hit["lat"]), float(hit["lon"]), hit.get("display_name")
    return None


TSDB = "https://www.thesportsdb.com/api/v1/json/123"     # free public key: ~30 requests a minute
_TSDB_TEAMS: dict[str, dict | None] = {}
_TSDB_LAST = [0.0]


def _country_code(country: str | None) -> str | None:
    from .nations import NATIONS
    c = re.sub(r"\s+(Amateur|Youth|Women)$", "", (country or "").strip(), flags=re.I)
    if re.fullmatch(r"[A-Z]{2}", c):
        return c                                     # already a code ("GB")
    return geo.COUNTRY_CODE.get(c) or NATIONS.get(c)


def thesportsdb_team(team: str) -> dict | None:
    """TheSportsDB's soccer team for a name (free key: its first hit only), or None when the hit's name is not
    plainly this team (a search answers with its best guess). Cached per run, at most one request per 2 s."""
    import time
    from .results2 import similarity
    if team in _TSDB_TEAMS:
        return _TSDB_TEAMS[team]
    wait = 2.0 - (time.monotonic() - _TSDB_LAST[0])
    if wait > 0:
        time.sleep(wait)
    _TSDB_LAST[0] = time.monotonic()
    try:
        d = _get(f"{TSDB}/searchteams.php?t=" + urllib.parse.quote(team), timeout=8.0)
    except Exception:  # noqa: BLE001
        return None                                  # not cached: tried again next time
    got = None
    for t in (d or {}).get("teams") or []:
        if (t.get("strSport") or "Soccer") != "Soccer":
            continue
        names = [t.get("strTeam") or ""] + [x.strip() for x in (t.get("strTeamAlternate") or "").split(",")]
        if any(n and similarity(team, n) >= 0.6 for n in names):
            got = t
        break
    _TSDB_TEAMS[team] = got
    return got


def _tsdb_city(t: dict):
    """(lat, lon, city label) of a TheSportsDB team's "location" ("St. Georges, Grenada") from the cities table."""
    import difflib
    loc = (t.get("strLocation") or "").strip()
    if not loc:
        return None
    parts = [x.strip() for x in loc.split(",") if x.strip()]
    city, country = parts[0], (parts[-1] if len(parts) > 1 else (t.get("strCountry") or ""))
    code = _country_code(country) or _country_code(t.get("strCountry"))
    if not code:
        return None
    name = city.replace("St. ", "Saint ").replace("St ", "Saint ")
    try:
        c = geo.cities()
    except Exception:  # noqa: BLE001
        return None
    rows = c[c.country_code == code]
    for q in (geo.norm(city), geo.norm(name)):
        hit = rows[rows.key == q]
        if not len(hit):            # "St. Georges" → "Saint George's"
            close = difflib.get_close_matches(q, list(rows.key), n=1, cutoff=0.85)
            hit = rows[rows.key == close[0]] if close else hit
        if len(hit):
            r = hit.sort_values("population", ascending=False).iloc[0]
            return float(r.latitude), float(r.longitude), loc
    return None


def _same_country(t: dict, country: str | None) -> bool:
    a, b = _country_code(country), _country_code(t.get("strCountry"))
    return not (a and b and a != b)                  # unknown on either side: no objection


def thesportsdb_ground(team: str, country: str | None = None):
    """(lat, lon, label) of a club's own ground: TheSportsDB names the stadium ("strStadium"), placed by its
    Wikipedia page or OpenStreetMap, and accepted only within 40 km of the club's TheSportsDB city (when known)
    and in `country` (the competition's, when known). None otherwise."""
    t = thesportsdb_team(team)
    if not t or not _same_country(t, country):
        return None
    stadium = (t.get("strStadium") or "").strip()
    if not stadium:
        return None
    city = _tsdb_city(t)
    town = (t.get("strLocation") or "").split(",")[0].strip()
    for fn, q in ((wikipedia, stadium), (nominatim_stadium, f"{stadium}, {town}" if town else stadium)):
        try:
            hit = fn(q)
        except Exception:  # noqa: BLE001
            hit = None
        if hit and (city is None or km(city[:2], hit[:2]) < 40):
            if city is None and country and _country_code(country):
                from .nations import in_country
                if not in_country(hit[0], hit[1], _country_code(country)):
                    continue
            return hit[0], hit[1], f"{stadium} ({t.get('strTeam')}, {t.get('strLocation') or t.get('strCountry')})"
    return None


def thesportsdb_location(team: str, country: str | None = None):
    """(lat, lon, label) of a team's home city from TheSportsDB (free public key): its "location" field, e.g.
    "St. Georges, Grenada", placed with the cities table. None if unknown."""
    t = thesportsdb_team(team)
    if not t or not _same_country(t, country):
        return None
    got = _tsdb_city(t)
    return (got[0], got[1], f"{t.get('strStadium') or got[2]}, {got[2]}") if got else None
def km(a, b) -> float:
    """Great-circle distance in km between (lat, lon) pairs."""
    import math
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 6371 * 2 * math.asin(math.sqrt(h))


def nominatim(name: str):
    q = urllib.parse.urlencode({"q": name, "format": "json", "limit": 1})
    data = _get(f"https://nominatim.openstreetmap.org/search?{q}")
    if data:
        return float(data[0]["lat"]), float(data[0]["lon"]), data[0].get("display_name")
    return None


def offline(name: str):
    if not (RAW / "stadiums.csv").exists():      # tables not downloaded: python scripts/fetch_data.py --live
        return None
    s = pd.read_csv(RAW / "stadiums.csv", encoding="latin-1")
    key = geo.norm(name)
    for r in s.itertuples():
        if key in (geo.norm(r.Stadium), geo.norm(r.Team), geo.norm(str(r.FDCOUK))):
            return float(r.Latitude), float(r.Longitude), f"{str(r.Stadium).strip()} ({str(r.City).strip()})"
    if not (RAW / "csv-cities.csv.gz").exists():
        return None
    c = geo.cities()
    hit = c[c.key == key]
    if len(hit):
        h = hit.iloc[0]
        return float(h.latitude), float(h.longitude), f"{h['name']}, {h.country_code} (city centre)"
    return None


def lookup(name: str, con=None) -> dict:
    """Returns {lat, lon, source, label, notes[]}; never raises."""
    notes = []
    if con is not None:
        from . import db
        v = db.find_venue(con, name)
        if v:
            return {"lat": v["lat"], "lon": v["lon"], "source": v["source"], "label": v["name"],
                    "notes": [f"saved venue (verified {v['verified_at']})"]}
    for fn, src in ((wikipedia, "wikipedia"), (nominatim, "openstreetmap")):
        try:
            r = fn(name)
            if r:
                return {"lat": r[0], "lon": r[1], "source": src, "label": r[2], "notes": notes}
            notes.append(f"{src}: no coordinates found")
        except Exception as e:  # network blocked, timeout, bad JSON
            notes.append(f"{src} unavailable ({type(e).__name__})")
    r = offline(name)
    if r:
        return {"lat": r[0], "lon": r[1], "source": "offline table", "label": r[2], "notes": notes}
    notes.append("Lookup unavailable — please enter coordinates manually.")
    return {"lat": None, "lon": None, "source": None, "label": None, "notes": notes}

"""KickoffAPI as a fixture source: upcoming rows, their fields, and where its odds are. Key never printed.
Run by the tennis workflow with cmd=kickoff-probe (about 9 requests of the free 100 a day)."""
import json
import os
import urllib.error
import urllib.request
from datetime import date, timedelta

key = os.environ.get("KICKOFF_API") or ""
H = {"User-Agent": "astro-football-research (GitHub Actions)", "Accept": "application/json", "x-api-key": key}
base = "https://api.kickoffapi.com/api/v2"
t = date.today() + timedelta(days=1)


def get(url):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=60) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read()[:900].decode("utf-8", "replace")


def show(label, url):
    st, b = get(url)
    print(f"{label}: {st} | {b[:900].replace(key, '***') if key else b[:900]}")


if not key:
    raise SystemExit("KICKOFF_API not set")
for dd in (2, 3):
    st, b = get(f"{base}/fixtures?date={t + timedelta(days=dd - 1)}")
    dj = json.loads(b) if st == 200 else {}
    print(f"fixtures day +{dd}:", st, len(dj.get("data") or []), (dj.get("meta") or {}).get("nextCursor"))
st, b = get(f"{base}/fixtures?date={t}")
d = json.loads(b) if st == 200 else {}
rows = d.get("data") or []
if rows:
    fid, lid = rows[0]["id"], rows[0]["league"]["id"]
    st, b = get(f"{base}/fixtures/{fid}")
    full = json.loads(b).get("data") if st == 200 else {}
    print("detail keys:", sorted(full), "| venue-ish:", {k: v for k, v in full.items() if k in ("venue", "country", "city", "stadium")})
    print("detail content keys:", sorted((full.get("content") or {})) if isinstance(full.get("content"), dict) else type(full.get("content")))
    show("league by id", f"{base}/leagues/{lid}")
    show("leagues?id", f"{base}/leagues?id={lid}")
    st, b = get(f"{base}/odds?fixture={fid}")
    od = json.loads(b).get("data") if st == 200 else []
    print("bet types:", sorted({(o["betType"]["id"], o["betType"]["name"]) for o in od}))
    print("bookmakers:", sorted({o["bookmaker"]["name"] for o in od}))
    for o in od:
        if "over" in o["betType"]["name"].lower():
            print("  o/u:", o["betType"], [v["value"] for v in o["values"]][:20])
    show("account", f"{base}/account/status")
raise SystemExit
st, b = get(f"{base}/fixtures?date={t}")
d = json.loads(b) if st == 200 else {}
rows = d.get("data") or []
print("fixtures tomorrow:", st, "| count (first page)", len(rows), "| meta", d.get("meta"))
if rows:
    print("keys:", sorted(rows[0]))
    print("status values:", sorted({json.dumps(r.get("status")) for r in rows})[:10])
    print("leagues:", sorted({json.dumps(r.get("league"))[:120] for r in rows})[:60])
    print("sample:", json.dumps(rows[0])[:1500])
    fid = rows[0].get("id")
    for label, url in [("odds?fixture", f"{base}/odds?fixture={fid}"), ("odds?fixtureId", f"{base}/odds?fixtureId={fid}"),
                       ("fixtures/id/odds", f"{base}/fixtures/{fid}/odds"), ("fixtures/id", f"{base}/fixtures/{fid}"),
                       ("odds?date", f"{base}/odds?date={t}")]:
        show(label, url)
else:
    print(b[:600])
for label, url in [("openapi", "https://api.kickoffapi.com/openapi.json"), ("v2 root", base), ("leagues", f"{base}/leagues")]:
    show(label, url)

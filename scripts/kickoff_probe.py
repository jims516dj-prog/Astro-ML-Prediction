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

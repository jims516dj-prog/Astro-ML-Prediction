"""TheSportsDB (free public key 123) as a fixture source: soccer games per day, their fields, venues, odds."""
import json
import urllib.error
import urllib.request
from collections import Counter
from datetime import date, timedelta

base = "https://www.thesportsdb.com/api/v1/json/123"
H = {"User-Agent": "astro-football-research (GitHub Actions)", "Accept": "application/json"}


def get(url):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=60) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read()[:600].decode("utf-8", "replace")


for dd in (0, 1, 2):
    d = date.today() + timedelta(days=dd)
    st, b = get(f"{base}/eventsday.php?d={d}&s=Soccer")
    ev = (json.loads(b).get("events") or []) if st == 200 else []
    print(f"eventsday {d}: {st} | {len(ev)} game(s)" + ("" if st == 200 else f" | {b[:300]}"))
    if ev:
        if dd == 0:
            print("  keys:", sorted(ev[0]))
            print("  sample:", json.dumps(ev[0])[:1500])
        print("  leagues:", Counter(e.get("strLeague") for e in ev).most_common(60))
        print("  with venue:", sum(bool(e.get("strVenue")) for e in ev), "| with time:", sum(bool(e.get("strTimestamp")) for e in ev),
              "| statuses:", Counter(e.get("strStatus") for e in ev).most_common(5))
        print("  odds-like fields:", sorted({k for e in ev for k, v in e.items() if "odd" in k.lower() or "bet" in k.lower()}))
st, b = get(f"{base}/eventsnextleague.php?id=4328")
print("eventsnextleague EPL:", st, len((json.loads(b).get("events") or [])) if st == 200 else b[:200])

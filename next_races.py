"""Every Australian race jumping in the next hour, with each runner's best win price.

    ARBIFOLD_API_KEY=your_key python next_races.py [minutes]

Racing is on the Pro and Business plans (see https://arbifold.com/api/).
"""
import os
import sys

import requests

KEY = os.environ.get("ARBIFOLD_API_KEY", "")
if len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help"):
    print((__doc__ or "").strip())
    print("Usage: ARBIFOLD_API_KEY=your_key python " + sys.argv[0] + " [minutes ahead, default 60]")
    sys.exit(0)
within = int(sys.argv[1]) if len(sys.argv) > 1 else 60
r = requests.get("https://api.arbifold.com/v1/racing/races", headers={"X-Api-Key": KEY},
                 params={"within": within}, timeout=30)
if r.status_code != 200:
    sys.exit(f"{r.status_code}: {r.text[:200]}")
for race in r.json()["data"]:
    print(f"\n{race['venue']} R{race['race_number']} ({race['code']}) jumps {race['start_time']}")
    for m in race["markets"]:
        if m["key"] != "win":
            continue
        for o in sorted(m["outcomes"], key=lambda o: o["prices"][0]["price"] if o["prices"] else 999):
            if o["prices"]:
                b = o["prices"][0]
                print(f"  {str(o.get('number') or ''):>2} {o['name']:<24} {b['price']:>6.2f} at {b['bookmaker']}")

"""Ask every bookmaker for its price on a same game multi, and compare it with the legs multiplied out.

    ARBIFOLD_API_KEY=your_key python sgm_quote.py <event_id>

Lists the legs the event offers first (/sgm-legs), then prices the first two from different markets.
"""
import os
import sys

import requests

BASE = "https://api.arbifold.com/v1"
H = {"X-Api-Key": os.environ.get("ARBIFOLD_API_KEY", "")}
event_id = sys.argv[1]

legs = requests.get(f"{BASE}/events/{event_id}/sgm-legs", params={"markets": "main"},
                    headers=H, timeout=30).json()["data"]
pick = []
for m in legs["markets"]:  # one outcome from each of the first two markets
    if m["outcomes"]:
        pick.append(m["outcomes"][0]["ref"])
    if len(pick) == 2:
        break
print("legs:", pick)
q = requests.post(f"{BASE}/sgm/price", headers=H, json={"event_id": event_id, "legs": pick}, timeout=60).json()["data"]
for b in q.get("quoted", []):
    print(f"  {b['bookmaker']:<12} {b['price']:>6.2f}  legs multiplied {b.get('legs_product')}  ratio {b.get('ratio')}")
for b in q.get("refused", []):
    print(f"  {b['bookmaker']:<12} refused: {b['reason']}")

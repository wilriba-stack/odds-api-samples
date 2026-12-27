"""Ask every bookmaker for its price on a same game multi, and compare it with the legs multiplied out.

    ARBIFOLD_API_KEY=your_key python sgm_quote.py <event_id>

Lists the legs the event offers first (/sgm-legs), then prices a head-to-head leg with a total
"Over" leg, taking for each the outcome that the most bookmakers can put in a multi.
"""
import os
import sys

import requests

BASE = "https://api.arbifold.com/v1"
H = {"X-Api-Key": os.environ.get("ARBIFOLD_API_KEY", "")}
if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
    print((__doc__ or "").strip())
    print("Usage: ARBIFOLD_API_KEY=your_key python " + sys.argv[0] + " EVENT_ID")
    sys.exit(0)
event_id = sys.argv[1]

legs = requests.get(f"{BASE}/events/{event_id}/sgm-legs", params={"markets": "main"},
                    headers=H, timeout=30).json()["data"]


def widest(outcomes):
    """The outcome most bookmakers offer in a multi."""
    return max(outcomes, key=lambda o: len(o.get("bookmakers", [])), default=None)


# A result leg: head to head, or the three-way result where a draw is possible (soccer).
result = next((m for m in legs["markets"] if m["key"] in ("h2h", "result_match_3w") and m["outcomes"]), None)
# A total leg: an "Over" line of the match total.
TOTALS = ("total_points_ou", "total_goals_ou", "total_runs_ou", "total_games_ou")
total = next((m for m in legs["markets"] if m["key"] in TOTALS), None)
overs = [o for o in (total or {}).get("outcomes", []) if o["label"].startswith("Over")]
if not result or not overs:
    sys.exit("This event has no head-to-head and total legs to combine yet. Try a game nearer its start.")
pick = [widest(result["outcomes"])["ref"], widest(overs)["ref"]]
print("legs:", pick)
q = requests.post(f"{BASE}/sgm/price", headers=H, json={"event_id": event_id, "legs": pick}, timeout=60).json()["data"]
for b in q.get("quoted", []):
    print(f"  {b['bookmaker']:<12} {b['price']:>6.2f}  legs multiplied {b.get('legs_product')}  ratio {b.get('ratio')}")
for b in q.get("refused", []):
    print(f"  {b['bookmaker']:<12} refused: {b['reason']}")

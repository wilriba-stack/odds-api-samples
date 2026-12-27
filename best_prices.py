"""Best head-to-head price for every upcoming game in a sport, and who offers it.

    pip install requests
    ARBIFOLD_API_KEY=your_key python best_prices.py nba

Free keys: https://arbifold.com/api/  (Free plan prices are 5 minutes delayed.)
"""
import os
import sys

import requests

BASE = "https://api.arbifold.com/v1"
KEY = os.environ.get("ARBIFOLD_API_KEY", "")


def get(path, **params):
    r = requests.get(BASE + path, headers={"X-Api-Key": KEY}, params=params, timeout=30)
    if r.status_code != 200:
        sys.exit(f"{r.status_code}: {r.json().get('error', {}).get('message', r.text)[:200]}")
    print(f"(credits left this month: {r.headers.get('X-Credits-Remaining', '?')})", file=sys.stderr)
    return r.json()


def main(sport):
    events = get(f"/sports/{sport}/odds", markets="h2h")["data"]
    for ev in events:
        print(f"\n{ev['home']} v {ev['away']}  ({ev['commence_time']})")
        for m in ev.get("markets", []):
            if m["key"] not in ("h2h", "result_match_3w"):  # soccer: home / draw / away
                continue
            for o in m["outcomes"]:
                if not o["prices"]:
                    continue
                best = o["prices"][0]  # best price first
                avg = sum(p["price"] for p in o["prices"]) / len(o["prices"])
                print(f"  {o['name']:<28} best {best['price']:>6.2f} at {best['bookmaker']:<12} "
                      f"average {avg:.2f} over {len(o['prices'])} books")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help"):
        print((__doc__ or "").strip())
        print("Usage: ARBIFOLD_API_KEY=your_key python " + sys.argv[0] + " [sport, e.g. nba]")
        sys.exit(0)
    main(sys.argv[1] if len(sys.argv) > 1 else "nba")

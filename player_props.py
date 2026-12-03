"""NBA player points: where one Australian bookmaker is well above the others.

    pip install requests
    ARBIFOLD_API_KEY=your_key python player_props.py

Free keys, no card: https://arbifold.com/api/  (Free plan prices are 5 minutes delayed.)
"""
import os
import sys
from datetime import datetime, timezone
from statistics import median

import requests

BASE = os.environ.get("ARBIFOLD_API_BASE", "https://api.arbifold.com/v1")
KEY = os.environ.get("ARBIFOLD_API_KEY", "")
MIN_BOOKS = 5       # ignore lines only a few bookmakers price
MIN_GAP = 0.08      # 8% above the median of the others
MAX_PRICE = 4.0     # bookmakers are always far apart on longshots


def get(path, **params):
    r = requests.get(BASE + path, headers={"X-Api-Key": KEY}, params=params, timeout=30)
    if r.status_code != 200:
        sys.exit(f"{r.status_code}: {r.json().get('error', {}).get('message', r.text)[:200]}")
    return r


def australian_bookmakers():
    """Listing bookmakers costs no credits."""
    books = get("/bookmakers").json()["data"]
    return [b["key"] for b in books if b["region"] == "au" and b["kind"] == "bookmaker"]


def minutes_since(iso):
    moved = datetime.fromisoformat(iso.replace("Z", "+00:00"))
    return int((datetime.now(timezone.utc) - moved).total_seconds() // 60)


def standouts(events):
    for ev in events:
        for market in ev["markets"]:
            for o in market["outcomes"]:
                prices = o["prices"]
                if len(prices) < MIN_BOOKS:
                    continue
                top = max(p["price"] for p in prices)
                # brands on one platform show the same price: keep them together, not as two opinions
                best = [p for p in prices if p["price"] == top]
                others = [p["price"] for p in prices if p["price"] < top]
                if top > MAX_PRICE or len(others) < MIN_BOOKS - 1:
                    continue
                gap = top / median(others) - 1
                if gap >= MIN_GAP:
                    yield gap, ev, o, best, median(others), len(prices)


def main():
    books = australian_bookmakers()
    r = get("/sports/nba/odds", markets="player_points,player_points_ou", bookmakers=",".join(books))
    rows = sorted(standouts(r.json()["data"]), key=lambda x: -x[0])
    print(f"{len(books)} Australian bookmakers, {len(rows)} prices at least {MIN_GAP:.0%} above the rest\n")
    for gap, ev, o, best, mid, n in rows[:15]:
        names = ", ".join(b["bookmaker"] for b in best)
        print(f"{o['player']:<16} {o['name']:<5} {o['line']:>4}  {best[0]['price']:.2f} {names} "
              f"(others {mid:.2f}, {n} books, +{gap:.0%}, moved {minutes_since(best[0]['changed_at'])} min ago)")
    print("\nCredits left this month:", r.headers.get("X-Credits-Remaining", "?"))


if __name__ == "__main__":
    main()

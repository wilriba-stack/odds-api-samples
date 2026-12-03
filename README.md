# Arbifold Odds API samples

Short, working examples for the [Arbifold Odds API](https://arbifold.com/api/): Australian bookmaker odds, player
props, each bookmaker's own same game multi prices, and horse and greyhound racing.

You need an API key. A free key needs no card and gets 500 credits a month (odds on the free plan are 5 minutes
delayed): [arbifold.com/api](https://arbifold.com/api/).

| file | what it does |
|---|---|
| `best_prices.py` | The best head-to-head price for every upcoming game in a sport, and which bookmaker has it |
| `next_races.py` | Every Australian race jumping in the next hour, with each runner's best win price (racing plans) |
| `sgm_quote.py` | Asks every bookmaker for its same game multi price (a head-to-head leg with a total Over leg) and compares it with the legs multiplied out |
| `player_props.py` | NBA player points: prices well above the other Australian bookmakers, with brands that share a price grouped |
| `best_prices.mjs` | The best prices again, in Node 18+ with no packages |
| `Code.gs` | Loads the best prices into a Google Sheet |

## Run them

Python (needs `pip install requests`):

```
ARBIFOLD_API_KEY=your_key python best_prices.py nba
ARBIFOLD_API_KEY=your_key python next_races.py 60
ARBIFOLD_API_KEY=your_key python player_props.py
ARBIFOLD_API_KEY=your_key python sgm_quote.py <event_id>
```

Node:

```
ARBIFOLD_API_KEY=your_key node best_prices.mjs nba
```

Google Sheets: open Extensions > Apps Script, paste `Code.gs`, put your key in `API_KEY` and run
`loadOdds`. Each run costs credits, so keep any timed trigger to every 15 minutes or slower.

Sport keys (`nba`, `nfl`, `afl`, `nrl`, `epl`, `ufc` ...) come from `GET /v1/sports`.

## More

- Docs: [arbifold.com/api/docs](https://arbifold.com/api/docs/)
- Every market type, sport by sport: [arbifold.com/api/markets](https://arbifold.com/api/markets/)
- OpenAPI spec: `https://api.arbifold.com/v1/openapi.json`

Odds information only. Arbifold takes no bets. 18+.

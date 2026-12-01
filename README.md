# Arbifold Odds API samples

Short, working examples for the [Arbifold Odds API](https://arbifold.com/api/): Australian bookmaker odds, player
props, each bookmaker's own same game multi prices, and horse and greyhound racing.

You need an API key. A free key needs no card and gets 500 credits a month (odds on the free plan are 5 minutes
delayed): [arbifold.com/api](https://arbifold.com/api/).

| file | what it does |
|---|---|
| `python/best_prices.py` | The best head-to-head price for every upcoming game in a sport, and which bookmaker has it |
| `python/next_races.py` | Every Australian race jumping in the next hour, with each runner's best win price (racing plans) |
| `python/sgm_quote.py` | Asks every bookmaker for its same game multi price and compares it with the legs multiplied out |
| `node/best_prices.mjs` | The best prices again, in Node 18+ with no packages |
| `apps-script/Code.gs` | Loads the best prices into a Google Sheet |

## Run them

Python (needs `pip install requests`):

```
ARBIFOLD_API_KEY=your_key python python/best_prices.py nba
ARBIFOLD_API_KEY=your_key python python/next_races.py 60
ARBIFOLD_API_KEY=your_key python python/sgm_quote.py <event_id>
```

Node:

```
ARBIFOLD_API_KEY=your_key node node/best_prices.mjs nba
```

Google Sheets: open Extensions > Apps Script, paste `apps-script/Code.gs`, put your key in `API_KEY` and run
`loadOdds`. Each run costs credits, so keep any timed trigger to every 15 minutes or slower.

Sport keys (`nba`, `nfl`, `afl`, `nrl`, `epl`, `ufc` ...) come from `GET /v1/sports`.

## More

- Docs: [arbifold.com/api/docs](https://arbifold.com/api/docs/)
- Every market type, sport by sport: [arbifold.com/api/markets](https://arbifold.com/api/markets/)
- OpenAPI spec: `https://api.arbifold.com/v1/openapi.json`

Odds information only. Arbifold takes no bets. 18+.

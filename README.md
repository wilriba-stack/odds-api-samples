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

Sport keys (`nba`, `nfl`, `afl`, `nrl`, `epl`, `ufc` ...) come from `GET /v1/sports`. Soccer games print three prices: home, draw and away. `best_prices.py`, `best_prices.mjs`, `next_races.py` and `sgm_quote.py` print their arguments with `--help`.

## Use it from an AI assistant (MCP)

There is a hosted MCP server at `https://api.arbifold.com/mcp`, so there is nothing to install. It has 29 tools: odds,
one game, in-play odds, pick'em lines, promos, injuries, confirmed soccer lineups, same game multi
prices, futures, racing, player form and hit rates,
results, closing prices, odds at a past time, bet grading, bookmaker links and your usage.
Calls use your plan's credits like any other call.

### Claude (claude.ai)

1. Make a key just for Claude at [arbifold.com/api/keys](https://arbifold.com/api/keys/).
2. Open [claude.ai/customize/connectors](https://claude.ai/customize/connectors) (or **Customize > Connectors** on claude.ai), press **+** and choose **Add custom connector**.
3. Name it Arbifold and paste `https://api.arbifold.com/mcp?api_key=YOUR_KEY` as the server URL.
4. Press **Continue**. If it asks about authentication, choose **No sign in**.
5. In a chat press **+ > Connectors** and switch Arbifold on.
6. Ask: "Best price on each NBA team at an Australian bookie?"

Free Claude accounts can have one custom connector. If your Claude shows a **Request headers** section, use the plain
address `https://api.arbifold.com/mcp` and put your key there as `X-Api-Key`, which keeps it out of the link. To stop
using it, remove the connector and revoke the key.

### Other apps and Claude Code

For clients that take a JSON config:

```json
{
  "mcpServers": {
    "arbifold-odds": {
      "type": "http",
      "url": "https://api.arbifold.com/mcp",
      "headers": { "X-Api-Key": "YOUR_KEY" }
    }
  }
}
```

Claude Code:

```
claude mcp add --transport http arbifold-odds https://api.arbifold.com/mcp --header "X-Api-Key: YOUR_KEY"
```

`Authorization: Bearer YOUR_KEY` works too. Setup notes: [arbifold.com/api/docs/#mcp](https://arbifold.com/api/docs/#mcp)

## More

- Docs: [arbifold.com/api/docs](https://arbifold.com/api/docs/)
- Every market type, sport by sport: [arbifold.com/api/markets](https://arbifold.com/api/markets/)
- OpenAPI spec: `https://api.arbifold.com/v1/openapi.json`

Odds information only. Arbifold takes no bets. 18+.

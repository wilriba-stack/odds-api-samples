// Best head-to-head price for every upcoming game in a sport (Node 18+, no packages).
//   ARBIFOLD_API_KEY=your_key node best_prices.mjs nba
if (["-h", "--help"].includes(process.argv[2])) {
  console.log("Usage: ARBIFOLD_API_KEY=your_key node best_prices.mjs [sport, e.g. nba]");
  process.exit(0);
}
const sport = process.argv[2] || "nba";
const res = await fetch(`https://api.arbifold.com/v1/sports/${sport}/odds?markets=h2h`, {
  headers: { "X-Api-Key": process.env.ARBIFOLD_API_KEY || "" },
});
const body = await res.json();
if (!res.ok) { console.error(res.status, body.error?.message); process.exit(1); }
console.error(`credits left: ${res.headers.get("x-credits-remaining")}`);
for (const ev of body.data) {
  console.log(`\n${ev.home} v ${ev.away} (${ev.commence_time})`);
  for (const m of ev.markets.filter((m) => m.key === "h2h" || m.key === "result_match_3w")) {
    for (const o of m.outcomes.filter((o) => o.prices.length)) {
      const best = o.prices[0]; // best price first
      const avg = o.prices.reduce((s, p) => s + p.price, 0) / o.prices.length;
      console.log(`  ${o.name.padEnd(28)} best ${best.price.toFixed(2)} at ${best.bookmaker.padEnd(12)} avg ${avg.toFixed(2)}`);
    }
  }
}

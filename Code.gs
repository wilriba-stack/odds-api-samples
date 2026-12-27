/**
 * Google Sheets: Extensions > Apps Script, paste this file, set API_KEY, run loadOdds.
 * Writes one row per team: game, start, team, best price, bookmaker, market average, books.
 * Add a time-driven trigger (every 15 minutes) to keep it fresh; each run costs credits.
 */
const API_KEY = 'YOUR_API_KEY';
const SPORT = 'nba'; // any key from https://api.arbifold.com/v1/sports

function loadOdds() {
  const url = 'https://api.arbifold.com/v1/sports/' + SPORT + '/odds?markets=h2h';
  const res = UrlFetchApp.fetch(url, { headers: { 'X-Api-Key': API_KEY }, muteHttpExceptions: true });
  if (res.getResponseCode() !== 200) throw new Error(res.getContentText().slice(0, 300));
  const rows = [['Game', 'Start (UTC)', 'Team', 'Best price', 'Bookmaker', 'Average', 'Books']];
  JSON.parse(res.getContentText()).data.forEach(function (ev) {
    (ev.markets || []).filter(function (m) { return m.key === 'h2h' || m.key === 'result_match_3w'; }).forEach(function (m) {
      m.outcomes.forEach(function (o) {
        if (!o.prices.length) return;
        const avg = o.prices.reduce(function (s, p) { return s + p.price; }, 0) / o.prices.length;
        rows.push([ev.home + ' v ' + ev.away, ev.commence_time, o.name, o.prices[0].price,
                   o.prices[0].bookmaker, Math.round(avg * 100) / 100, o.prices.length]);
      });
    });
  });
  const sh = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(SPORT) ||
             SpreadsheetApp.getActiveSpreadsheet().insertSheet(SPORT);
  sh.clearContents();
  sh.getRange(1, 1, rows.length, rows[0].length).setValues(rows);
}

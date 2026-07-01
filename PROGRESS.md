# Project Progress

## Done
- Initialized Flask app (app.py)
- Created GET /api/predictions/<fixture_id> route
  - Proxies request to API-Football /predictions endpoint
  - Returns raw JSON to client
- .env setup with python-dotenv (key: API_FOOTBALL_KEY)
- .env.example, .gitignore, requirements.txt in place
- Confirmed end-to-end: fixture 1489413 returns valid prediction data
- Built HTML frontend (templates/index.html) served at /
  - Fetches and displays team names, predicted winner, win/draw/loss percentages
  - Currently hardcoded to fixture 1489413
- Styled prediction page
  - Dark navy background (#0f1923), dusty blue accent (#7eb8c9)
  - Card layout with three percentage boxes (home / draw / away)
  - Predicted winner box highlighted in accent color
- Made fixture display dynamic
  - New GET /api/fixtures/today route fetches today's fixtures from API-Football
  - Frontend fetches all predictions in parallel (Promise.allSettled)
  - Fixtures with no prediction data are silently skipped
  - Fixed team name wrapping in card header (flex layout, each element its own item)
- **v1 functionally complete** — live data, styled cards, dynamic fixtures

## In Progress
- Nothing active

## Decisions & Why
- **Flask over Node/Express** — more comfortable in Python; keeps the stack simple for v1
- **API-Football /predictions over custom model** — fastest path to working predictions
  for v1; custom model is a future consideration
- **No database in v1** — predictions are fetched live per request; caching can be added
  later if API rate limits become a problem
- **Plain HTML/CSS/JS frontend** — no framework overhead; keeps the project approachable
  and fast to iterate on

## Next Steps (v1 — do these first)
- Nothing — v1 is complete

## Future Considerations (post-v1)
- Fixture search or date picker to browse upcoming matches
- Caching API responses to stay within free-tier rate limits

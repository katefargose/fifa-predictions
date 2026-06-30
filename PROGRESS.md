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
- Style the prediction page (clean cards, one accent color)

## Future Considerations (post-v1)
- Make the fixture ID dynamic (input field or URL param) instead of hardcoded
- Fixture search or date picker to browse upcoming matches
- Caching API responses to stay within free-tier rate limits

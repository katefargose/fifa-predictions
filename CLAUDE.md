# FIFA Match Prediction Site

## Purpose
A football match prediction web app. The backend fetches predictions from API-Football
and serves them to a plain HTML/CSS/JS frontend. No custom ML model — v1 relies entirely
on API-Football's /predictions endpoint.

## Tech Stack
- **Backend:** Python 3 + Flask
- **Frontend:** Plain HTML / CSS / JS (no framework)
- **Database:** None (v1)
- **Predictions data:** API-Football (api-sports.io) — /predictions endpoint

## Key Files
| File | Purpose |
|------|---------|
| app.py | Flask app — all backend routes |
| requirements.txt | Python dependencies |
| .env | API key (never committed) — contains `API_FOOTBALL_KEY` |
| .env.example | Template showing expected env var names |
| .gitignore | Excludes .env, venv/, __pycache__ |

## Running Locally
```bash
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # then add your real key
python app.py
```
Server runs at http://127.0.0.1:5000

## Conventions
- API key is always loaded from .env via python-dotenv — never hardcoded
- The env variable name is `API_FOOTBALL_KEY`
- Keep routes in app.py until complexity justifies splitting
- Frontend lives in a /static or /templates folder (not created yet)
- All API calls to api-sports.io use the header `x-apisports-key`
- This is a learning project — explain non-obvious decisions briefly rather than just implementing silently

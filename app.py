import os
import requests
from datetime import date
from flask import Flask, jsonify, render_template
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

API_KEY = os.getenv("API_FOOTBALL_KEY")
API_BASE = "https://v3.football.api-sports.io"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/fixtures/today")
def get_fixtures_today():
    today = date.today().isoformat()
    response = requests.get(
        f"{API_BASE}/fixtures",
        params={"date": today},
        headers={"x-apisports-key": API_KEY},
    )
    data = response.json()
    fixtures = [
        {
            "fixture_id": f["fixture"]["id"],
            "home": f["teams"]["home"]["name"],
            "away": f["teams"]["away"]["name"],
        }
        for f in data.get("response", [])
    ]
    return jsonify(fixtures)


@app.route("/api/predictions/<int:fixture_id>")
def get_predictions(fixture_id):
    response = requests.get(
        f"{API_BASE}/predictions",
        params={"fixture": fixture_id},
        headers={
            "x-apisports-key": API_KEY,
        },
    )
    return jsonify(response.json()), response.status_code


if __name__ == "__main__":
    app.run(debug=True)

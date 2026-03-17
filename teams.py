from dotenv import load_dotenv
import os
import requests
import pandas as pd

load_dotenv()

API_KEY = os.getenv("API_KEY")
if not API_KEY:
    raise ValueError("API_KEY not found. Check your .env file.")


url = "https://api.balldontlie.io/v1/teams"

headers = {
    "Authorization": API_KEY
}

response = requests.get(url, headers=headers, timeout=30)

print("Status code:", response.status_code)

if response.status_code != 200:
    print("Request failed.")
    print("Response:", response.text)
    raise SystemExit()

data = response.json()["data"]

rows = []

for team in data:
    rows.append({
        "team_id": team["id"],
        "full_name": team["full_name"],
        "city": team["city"],
        "conference": team["conference"],
        "division": team["division"],
        "abbreviation": team["abbreviation"]
    })

df = pd.DataFrame(rows)
df.to_csv("nba_teams.csv", index=False)

print("nba_teams.csv saved successfully")
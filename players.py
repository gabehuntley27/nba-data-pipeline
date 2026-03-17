from dotenv import load_dotenv
import os
import requests
import pandas as pd

load_dotenv()

API_KEY = os.getenv("API_KEY")

url = "https://api.balldontlie.io/v1/players"

headers = {
    "Authorization": API_KEY
}

response = requests.get(url, headers=headers)
data = response.json()["data"]

rows = []

for player in data:
    rows.append({
        "player_id": ["id"],
        "first_name": player["first_name"],
        "last_name": player["last_name"],
        "position": player["position"],
        "team_id": player["team"]["id"],
        "team_name": player["team"]["full_name"]
    })

df = pd.DataFrame(rows)
df.to_csv("nba_players.csv", index=False)

print("nba_players.csv saved successfully")
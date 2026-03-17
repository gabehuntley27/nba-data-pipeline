import pandas as pd
import sqlite3

# connect to a SQLite database file
conn = sqlite3.connect("nba_data.db")

# load CSV files
players_df = pd.read_csv("nba_players.csv")
teams_df = pd.read_csv("nba_teams.csv")

# write them into database tables
players_df.to_sql("players", conn, if_exists="replace", index=False)
teams_df.to_sql("teams", conn, if_exists="replace", index=False)

print("Data loaded into nba_data.db successfully")

# close connection
conn.close()
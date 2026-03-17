import sqlite3
import pandas as pd

conn = sqlite3.connect("nba_data.db")

query = """
SELECT first_name, last_name, team_name
FROM players
LIMIT 10;
"""

df = pd.read_sql_query(query, conn)

print(df)

conn.close()
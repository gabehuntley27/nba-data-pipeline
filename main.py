import os
import subprocess
from datetime import datetime

# function to print time-stamped messages
def log(message):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_message = f"[{now}] {message}"
    
    print(log_message)
    
    with open("pipeline.log", "a") as f:
        f.write(log_message + "\n")

log("Starting pipeline...\n")

# Step 1: Check for CSV files
if not os.path.exists("nba_teams.csv"):
    log("teams.csv not found → running teams.py")
    subprocess.run(["python", "teams.py"])
else:
    log("teams.csv already exists")

if not os.path.exists("nba_players.csv"):
    log("players.csv not found → running players.py")
    subprocess.run(["python", "players.py"])
else:
    log("players.csv already exists")

# Step 2: Check for database
if not os.path.exists("nba_data.db"):
    log("Database not found → loading data")
    subprocess.run(["python", "load_to_db.py"])
else:
    log("Database already exists")

# Step 3: Always run query
log("\nRunning query...")
subprocess.run(["python", "query_data.py"])

log("\nPipeline complete!")
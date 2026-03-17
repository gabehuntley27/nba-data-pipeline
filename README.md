# NBA Data Pipeline

This project is a full data pipeline that pulls NBA data from an API, processes it, stores it in a database, and runs SQL queries.

## 🚀 Pipeline Flow

API → Python → CSV → SQLite → SQL Query

## 📁 Project Files

- `teams.py` → pulls NBA team data
- `players.py` → pulls NBA player data
- `load_to_db.py` → loads CSV data into SQLite database
- `query_data.py` → runs SQL queries on the data
- `main.py` → runs the full pipeline
- `requirements.txt` → dependencies

## ⚙️ Setup

Install dependencies:

```bash
python -m pip install -r requirements.txt

# ETL Pipeline — Portfolio Project 1
## Technologies: Python, Docker, Neon Postgres, Railway, Pandas

This project is a simple but complete ETL pipeline that:
1. Fetches data from a public API
2. Transforms it into a cleaned dataset
3. Loads it into a Neon PostgreSQL database
4. Automatically runs daily using Railway Scheduled Jobs

## Features:
1. Robust ETL with error handling + retries
2. Logs saved to logs/etl.log
3. Processed files saved in data/processed/
4. Dockerized and deployable anywhere
5. Daily scheduled job running in the cloud

## Project Stracture:
project-1/
│   Dockerfile
│   requirements.txt
│   README.md
│
├── src/
│   ├── run_etl.py
│   ├── fetch/
│   │     ├── __init__.py
│   │     └── fetch_data.py
│   ├── transform/
│   │     ├── __init__.py
│   │     └── transform_data.py
│   └── load/
│   │     ├── __init__.py
│   |     └── load_data.py
│   |
├── data/
│   ├── processed/
│   └── raw/
├── logs/
│   └── etl.log
├── tests/
│   ├── test_db.py
│   ├── test_fetch.py
│   └── test_transform.py

## Running Locally (Docker):
docker build -t etl_project .
docker run --rm \
  -e NEON_CONN_STR="your_neon_connection_string" \
  -v $(pwd)/data:/app/data \
  -v $(pwd)/logs:/app/logs \
  etl_project

## Deployment Railway:
1. Push repo to GitHub
2. Create a Railway project and deploy from GitHub
3. Add env var
4. Railway auto-builds using the Dockerfile

## Schedule Job (Daily)
Railway → Settings → Deploy Triggers → Schedule
Example (01:00 JST daily):
0 16 * * *

## DataBase
Data loads into the table: data_cleaned

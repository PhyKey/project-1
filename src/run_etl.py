from pathlib import Path
import logging
import os
from src.fetch.fetch_data import fetch_data
from src.transform.transform_data import transform_data
from src.load.load_data import load_data_to_db
from dotenv import load_dotenv
load_dotenv(Path(__file__).resolve().parents[1].joinpath(".env"))

# Configure logging
from src.utils.logger import get_logger
logger = get_logger(__name__)

CONN_STR = os.getenv("DB_CONN_STR", "postgresql://neondb_owner:npg_UqCDb7LO8GJm@ep-fancy-mouse-a1ugksv6-pooler.ap-southeast-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require")

def run_etl():
    logger.info("Starting ETL process")
    raw_file = fetch_data()
    processed_file = transform_data(raw_file)
    load_data_to_db(processed_file, CONN_STR)
    logger.info(f"ETL run completed successfully")
    print("Done.")

if __name__ == "__main__":
    run_etl()
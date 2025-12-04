import logging
from pathlib import Path
import pandas as pd
import psycopg
from psycopg.rows import dict_row

# Configure logging
from src.utils.logger import get_logger
logger = get_logger(__name__)

from src.utils.retry import retry
@retry(times=3, delay=1, backoff=2)
def connect_db(conn_str:str):
    return psycopg.connect(conn_str, row_factory=dict_row)

def load_data_to_db(processed_file: Path, conn_str: str):
    logger.info(f"Loading processed data from {processed_file}")

    # Load DataFrame
    if processed_file.suffix == ".parquet":
        df = pd.read_parquet(processed_file)
    else:
        df = pd.read_csv(processed_file)
    
    # Convert rows to tuples
    rows = df.to_dict(orient="records")

    logger.info(f"Connecting to database")
    with connect_db(conn_str) as conn:
        with conn.cursor() as cur:
            for row in rows:
                cur.execute("""
                    INSERT INTO data_cleaned (user_id, post_id, title, body, title_lower, title_length, etl_loaded)
                    VALUES (%(user_id)s, %(post_id)s, %(title)s, %(body)s, %(title_lower)s, %(title_length)s, %(etl_loaded)s)
                    ON CONFLICT (post_id) DO UPDATE SET
                        user_id = EXCLUDED.user_id,
                        title = EXCLUDED.title,
                        body = EXCLUDED.body,
                        title_lower = EXCLUDED.title_lower,
                        title_length = EXCLUDED.title_length,
                        etl_loaded = EXCLUDED.etl_loaded;
                """, row)
            conn.commit()
    logger.info(f"Successfully loaded {len(rows)} records into the database")
    return True

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 3:
        print("Usage: python load_data.py path/to/processed_file <connection_string>")
        raise SystemExit(1)
    processed = Path(sys.argv[1])
    conn_str = sys.argv[2]
    load_data_to_db(processed, conn_str)
import json
from pathlib import Path
from datetime import datetime
import logging
import pandas as pd

# logging
from src.utils.logger import get_logger
logger = get_logger(__name__)

RAW_DIR = Path(__file__).resolve().parents[2].joinpath("data","raw")
PROCESSED_DIR = Path(__file__).resolve().parents[2].joinpath("data","processed")
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

def load_raw_data(raw_path: Path):
    with raw_path.open("r", encoding="utf-8") as fh:
        return json.load(fh)

def transform_data(raw_data: Path, out_path: Path = None):
    """Transforms raw JSON data into a cleaned Parquet file."""
    logger.info(f"Loading raw data from {raw_data}")
    data = load_raw_data(raw_data)
    df = pd.json_normalize(data)
    df = df.rename(columns={"userId": "user_id", "id": "post_id"})
    df = df[df["body"].astype(str).str.strip().astype(bool)]
    df = df.drop_duplicates(subset=["post_id"])

    if "title" in df.columns:
        df["title"] = df["title"].astype(str).str.strip()
        df["title_lower"] = df["title"].str.lower()
        df["title_length"] = df["title"].str.len()
    else:
        df["title_lower"] = ""
        df["title_length"] = 0

    df["etl_loaded"] = datetime.now().isoformat()

    if out_path is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        out_path = PROCESSED_DIR.joinpath(f"data_cleaned_{timestamp}.parquet")
    
    # Try parquet, fallback to CSV
    try:
        df.to_parquet(out_path, index=False)
        logger.info(f"Saved processed data to {out_path} (records={len(df)})")
    except Exception as e:
        logging.warning(f"Failed to save as Parquet due to {e}, falling back to CSV")
        out_path = out_path.with_suffix(".csv")
        df.to_csv(out_path, index=False)
        logger.info(f"Saved processed data to {out_path} records={len(df)}")
    return out_path

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python transform_data.py path/to/raw_file.json")
        raise SystemExit(1)
    raw = Path(sys.argv[1])
    out = transform_data(raw)
    print(f"Data successfully transformed ans saved to {out}")
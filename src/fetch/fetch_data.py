import json
import logging
from pathlib import Path
from datetime import datetime
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# Configure logging
from src.utils.logger import get_logger
logger = get_logger(__name__)

RAW_DIR = Path(__file__).resolve().parents[2].joinpath("data","raw")
RAW_DIR.mkdir(parents=True, exist_ok=True)

DEFAULT_URL = "https://jsonplaceholder.typicode.com/posts"

def requests_session_with_retries(total_retries: int = 3, backoff_factor: float = 0.3):
    session = requests.Session()
    retries = Retry(
        total = total_retries,
        backoff_factor = backoff_factor,
        status_forcelist = [429, 500, 502, 503, 504],
        allowed_methods = frozenset(["GET", "POST"])
    )
    adapter = HTTPAdapter(max_retries=retries)
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    return session

from src.utils.retry import retry
@retry(times=3, delay=1, backoff=2)
def fetch_data(url:str = DEFAULT_URL) -> Path:
    logger.info(f"Starting data fetch from {url}")
    session = requests_session_with_retries()
    response = session.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"data_{timestamp}.json"
    filepath = RAW_DIR.joinpath(filename)

    with filepath.open("w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)
        logger.info("Saved raw data to %s(records=%d)", filepath, len(data) if isinstance(data, list) else 1)
        return filepath
    
if __name__ == "__main__":
    try:
        saved = fetch_data()
        print(f"Data successfully fetched and saved to {saved}")
    except Exception as e:
        logging.exception("An error occurred during data fetch: %s", e)
        raise
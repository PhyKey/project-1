from src.fetch.fetch_data import fetch_data
from pathlib import Path

def test_fetch_run():
    file_path = fetch_data()
    assert Path(file_path).exists()
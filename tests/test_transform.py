from src.transform.transform_data import transform_data
from pathlib import Path

def test_transform_output(tmp_path):
    raw_file = tmp_path / "raw.json"
    raw_file.write_text('[{"userId": 1, "id": 1, "title": "Test Title", "body": "Test Body"}]', encoding="utf-8")
    processed_file = transform_data(raw_file)
    assert Path(processed_file).exists()
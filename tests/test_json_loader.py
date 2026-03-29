import pytest
import json
from src.datapipeline.ingestion.json_loader import load_json


def test_load_json(tmp_path):
    d = tmp_path / "test.json"
    d.write_text(json.dumps([{"col1": 1}]))
    data = load_json(str(d))
    assert len(data) == 1
    assert data[0]["col1"] == 1


def test_load_json_fails():
    with pytest.raises(Exception):
        load_json("non_existent_file.json")

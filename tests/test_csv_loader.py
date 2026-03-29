import pytest
from src.datapipeline.ingestion.csv_loader import load_csv


def test_load_csv(tmp_path):
    d = tmp_path / "test.csv"
    d.write_text("col1,col2\n1,2")
    data = load_csv(str(d))
    assert len(data) == 1
    assert data[0]["col1"] == 1


def test_load_csv_fails():
    with pytest.raises(Exception):
        load_csv("non_existent_file.csv")

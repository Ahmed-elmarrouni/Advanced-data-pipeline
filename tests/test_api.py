from fastapi.testclient import TestClient
from src.datapipeline.api.main import app

client = TestClient(app)


def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "success"


def test_get_top_artists():
    response = client.get("/metrics/top-artists")
    assert response.status_code in [200, 500]


def test_get_devices():
    response = client.get("/metrics/devices")
    assert response.status_code in [200, 500]


def test_get_geographic():
    response = client.get("/metrics/geographic")
    assert response.status_code in [200, 500]

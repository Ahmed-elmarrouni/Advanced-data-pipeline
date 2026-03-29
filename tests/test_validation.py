import pytest
from pydantic import ValidationError
from src.datapipeline.validation.models import ListenEvent


@pytest.fixture
def valid_data():
    return {
        "user_id": "123",
        "month_bucket": "2026-01",
        "listened_at": "1/27/2026",
        "track_id": "t1",
        "track_name": "Tetouan Vibes",
        "artist_name": "Ahmed",
        "duration_seconds": 150,
        "percentage_listened": 100.0,
        "device_type": "mobile",
        "country": "Sweden",
    }


def test_valid_listen_event(valid_data):
    event = ListenEvent(**valid_data)
    assert event.duration_seconds == 150
    assert event.listened_at.year == 2026


def test_invalid_duration_fails(valid_data):
    valid_data["duration_seconds"] = -10
    with pytest.raises(ValidationError):
        ListenEvent(**valid_data)


def test_invalid_percentage_fails(valid_data):
    valid_data["percentage_listened"] = 150.0
    with pytest.raises(ValidationError):
        ListenEvent(**valid_data)


def test_missing_field_fails(valid_data):
    del valid_data["user_id"]
    with pytest.raises(ValidationError):
        ListenEvent(**valid_data)

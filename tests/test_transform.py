from src.datapipeline.validation.models import ListenEvent
from src.datapipeline.transform.normalize import normalize_events


def test_normalize_events():
    event = ListenEvent(
        user_id="1",
        month_bucket="2026-01",
        listened_at="1/1/2026",
        track_id="t1",
        track_name="Song",
        artist_name="Artist",
        duration_seconds=10,
        percentage_listened=50.0,
        device_type="mobile",
        country="france",
    )
    data = normalize_events([event])

    assert len(data) == 1
    assert data[0]["country"] == "France"  # Verifies title capitalization rule
    assert isinstance(
        data[0]["listened_at"], str
    )  # Verifies datetime string conversion

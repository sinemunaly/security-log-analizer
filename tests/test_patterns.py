
from activity_log import ActivityLog


def test_singleton():
    first = ActivityLog()
    second = ActivityLog()

    assert first is second


def test_shared_records():
    first = ActivityLog()
    second = ActivityLog()

    first.records.clear()

    try:
        first.add("İnceleme başlatıldı.")
        assert len(second.records) == 1
        assert "İnceleme başlatıldı." in second.records[0]
    finally:
        first.records.clear()

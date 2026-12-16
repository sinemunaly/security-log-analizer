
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
        assert second.records[0]["action"] == "İnceleme başlatıldı."
        assert second.records[0]["time"]
    finally:
        first.records.clear()
# Singleton Testleri
#
# İlk test, oluşturulan iki referansın aynı nesneye
# ait olup olmadığını kontrol eder.
# İkinci test, eklenen işlem kayıtlarının ortak
# kullanılıp kullanılmadığını kontrol eder.
# Test sonunda kayıtlar temizlenir.


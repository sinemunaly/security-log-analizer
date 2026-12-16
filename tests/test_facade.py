
from security_facade import SecurityFacade
from analysis_config import AnalysisConfigBuilder


def test_read_files():
    facade = SecurityFacade()

    files = ["data/sample.csv", "data/sample.json"]
    records = facade.read_files(files)

    assert len(records) == 5


def test_facade_run():
    facade = SecurityFacade()
    config = AnalysisConfigBuilder().build()

    files = ["data/sample.csv", "data/sample.json"]
    records, incidents = facade.run(files, config)

    assert len(records) == 5
    assert len(incidents) == 2


# Facade Testleri
# İlk test dosyalardaki kayıtların doğru okunmasını kontrol eder.
# İkinci test okuma ve analiz işlemlerini birlikte kontrol eder.

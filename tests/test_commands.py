
from datetime import datetime
from incident import Incident
from activity_log import ActivityLog
from commands import InvestigateCommand, ResolveCommand, HistoryCommand


def test_investigate():
    event = Incident("Test", "192.168.1.10", datetime.now())

    command = InvestigateCommand(event)
    command.execute()

    assert event.status == "İnceleniyor"

    ActivityLog().records.clear()


def test_resolve():
    event = Incident("Test", "192.168.1.20", datetime.now())

    first = InvestigateCommand(event)
    first.execute()

    second = ResolveCommand(event)
    second.execute()

    assert event.status == "Çözüldü"

    ActivityLog().records.clear()


def test_history():
    log = ActivityLog()
    log.records.clear()

    event = Incident("Test", "192.168.1.30", datetime.now())

    command = InvestigateCommand(event)
    command.execute()

    history = HistoryCommand()
    history.execute()

    assert len(log.records) == 1

    log.records.clear()


# İlk test olayın incelemeye alınmasını kontrol ediyo.
# İkinci test olayın çözülmesini kontrol ediyo.
# Üçüncü test yapılan işlemin geçmişe eklenmesini kontrol ediyor.
# Testlerin sonunda işlem kayıtları temizleniyo.
# .

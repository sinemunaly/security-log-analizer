
from abc import ABC, abstractmethod
from activity_log import ActivityLog


class IncidentCommand(ABC):

    @abstractmethod
    def execute(self):
        pass


class InvestigateCommand(IncidentCommand):

    def __init__(self, incident):
        self.incident = incident

    def execute(self):
        self.incident.investigate()
        ip = self.incident.ip_address
        ActivityLog().add(ip + " incelemeye alındı.")


class ResolveCommand(IncidentCommand):

    def __init__(self, incident):
        self.incident = incident

    def execute(self):
        self.incident.resolve()
        ip = self.incident.ip_address
        ActivityLog().add(ip + " olayı çözüldü.")


class HistoryCommand(IncidentCommand):

    def execute(self):
        ActivityLog().show()


# Command Tasarım Kalıbı
# Güvenlik olayları üzerinde yapılan işlemleri ayrı komut sınıflarına ayırmak için kullandım.
# execute metodu ilgili komutun çalışmasını sağlıyo.
# Başarılı işlemler Singleton sınıfına kaydedildi.
# HistoryCommand kaydedilen işlemleri gösterir.
# Strategy kalıbı kullanılacak algoritmayı belirlerken command kalıbı yapılacak işlemi bir nesne olarak temsil ediyp.

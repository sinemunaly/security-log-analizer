
from datetime import datetime


class ActivityLog:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.records = []

        return cls._instance

    def add(self, message):
        record = {
            "time": datetime.now().strftime("%H:%M:%S"),
            "action": message
        }
        self.records.append(record)

    def show(self):
        print("\n--- Güvenlik İşlem Geçmişi ---")

        if not self.records:
            print("Henüz kayıt bulunmuyor.")
            return

        for number, record in enumerate(self.records, 1):
            print(f"{number}. [{record['time']}] {record['action']}")

        print(f"Toplam işlem: {len(self.records)}")

# Singleton Tasarım Kalıbı
#
# Bu sınıfı güvenlik işlemlerinin geçmişini tek bir yerde
# tutmak için oluşturdum.
# _instance değişkeni oluşturulan tek nesneyi saklar.
# __new__ metodu yeni bir nesne oluşturulmadan önce
# mevcut bir nesnenin olup olmadığını kontrol eder.
# add metodu yapılan işlemleri saat bilgisiyle kaydeder.
# show metodu kayıtları sıralı olarak ekrana yazdırır.
#
# Factory kalıbından farklı olarak burada amaç nesne
# türünü seçmek değil, tek bir nesnenin kullanılmasını sağlamak.
# Kayıtlar program açık olduğu sürece bellekte tutulur.


from datetime import datetime


class ActivityLog:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.records = []

        return cls._instance

    def add(self, message):
        time = datetime.now().strftime("%H:%M:%S")
        self.records.append(f"{time} - {message}")

    def show(self):
        if not self.records:
            print("Henüz işlem yapılmadı.")
        else:
            for record in self.records:
                print(record)

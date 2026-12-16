
from pathlib import Path
from log_reader import CSVLogAdapter, JSONLogAdapter
from detection import AnalysisContext
from detection import FailureBurstStrategy, FailureThenSuccessStrategy


class SecurityFacade:

    def read_files(self, files):
        records = []

        for file in files:
            suffix = Path(file).suffix.lower()

            if suffix == ".csv":
                reader = CSVLogAdapter()

            elif suffix == ".json":
                reader = JSONLogAdapter()

            else:
                raise ValueError("Unsupported file type")

            logs = reader.read_logs(file)
            records.extend(logs)

        return records

    def analyze(self, records, config):
        incidents = []

        if config.method == "burst" or config.method == "both":
            strategy = FailureBurstStrategy()
            context = AnalysisContext(strategy)
            incidents.extend(context.analyze(records, config))

        if config.method == "success" or config.method == "both":
            strategy = FailureThenSuccessStrategy()
            context = AnalysisContext(strategy)
            incidents.extend(context.analyze(records, config))

        return incidents

    def run(self, files, config):
        records = self.read_files(files)
        incidents = self.analyze(records, config)

        return records, incidents


# Facade Tasarım Kalıbı
# Bu sınıfı güvenlik analizini daha kolay yönetmek için oluşturdum.
# read_files metodu güvenlik kayıtlarını okur.
# analyze metodu kayıtları analiz eder.
# run metodu bu iki işlemi birlikte gerçekleştirir.
# Adapter farklı dosya türlerinin okunmasını sağlarken Facade birden fazla işlemin tek noktadan yönetilmesini sağlar.

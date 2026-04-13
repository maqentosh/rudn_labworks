import csv

from app.core.exceptions import BaseAppError


class CSVReader:
    def read(self, file_path):
        try:
            with open(file_path, "r", encoding="utf-8", newline="") as file:
                reader = csv.DictReader(file)
                rows = []

                for row in reader:
                    rows.append(row)

                return rows

        except Exception as e:
            raise BaseAppError(f"Ошибка CSV: {e}")
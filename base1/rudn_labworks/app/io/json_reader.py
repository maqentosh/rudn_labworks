import json
from app.core.exceptions import DataFormatError


class JSONReader:

    def read(self, path):
        try:
            with open(path, encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            raise DataFormatError(f"Ошибка JSON: {path}")

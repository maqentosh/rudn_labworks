from app.core.exceptions import ValidationError
from datetime import datetime
from app.core.exceptions import BaseAppError

def validate(record: dict) -> dict:

    if not isinstance(record, dict):
        raise BaseAppError("Некорректный формат записи")

    required = ["id", "amount", "category", "date"]

    for field in required:
        if field not in record:
            raise ValidationError(f"Нет поля {field}")

    try:
        amount = float(record["amount"])
    except Exception:
        raise ValidationError("amount не число")

    if amount <= 0:
        raise ValidationError("amount <= 0")

    if not record["category"].isalpha():
        raise ValidationError("category должна быть текстом")

    if not record["id"]:
        raise ValidationError("id пустой")

    try:
        datetime.strptime(record["date"], "%Y-%m-%d")
    except Exception:
        raise ValidationError("неверный формат даты")

    return {
        "id": record["id"],
        "amount": amount,
        "category": record["category"],
        "date": record["date"],
    }

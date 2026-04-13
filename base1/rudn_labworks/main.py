import json
import logging
import csv
from pathlib import Path

from app.io.registry import READERS
from app.services.validator import validate
from app.services.aggregator import aggregate
from app.core.exceptions import BaseAppError


logging.basicConfig(
    filename="app.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


def save_result(result: dict, path: str | Path) -> None:
    """
    Сохраняет итоговый результат в JSON файл.
    Ошибки записи логируются.
    """
    try:
        with open(path, "w", encoding="utf-8") as file:
            json.dump(result, file, indent=4, ensure_ascii=False)
    except Exception as e:
        logging.error(f"Ошибка сохранения файла: {e}")


def main(data_path="data", result_path="result.json"):
    """Основная функция обработки данных."""

    data_path = Path(data_path)
    result_path = Path(result_path)

    all_data = []
    errors = []

    total_files = 0
    success_files = 0

    for file in data_path.iterdir():
        reader = READERS.get(file.suffix)

        if not reader:
            continue

        total_files += 1
        file_failed = False
        seen_ids = set()

        # чтение файла
        try:
            raw = reader.read(file)

        except BaseAppError as e:
            logging.error(e)
            errors.append(f"{file}: {e}")
            continue

        except Exception as e:
            logging.error(e)
            errors.append(f"{file}: {e}")
            continue

        # обработка записей
        for r in raw:
            try:
                record_id = r.get("id")

                if record_id in seen_ids:
                    errors.append(f"{file}: Дубликат id {record_id}")
                    file_failed = True
                    continue

                seen_ids.add(record_id)

                valid = validate(r)
                all_data.append(valid)

            except BaseAppError as e:
                logging.error(e)
                errors.append(f"{file}: {e}")
                file_failed = True
                continue

        if not file_failed:
            success_files += 1

    # агрегация
    result = aggregate(all_data)

    # транзакционная запись JSON
    temp_file = result_path.with_suffix(".tmp")

    with open(temp_file, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=4, ensure_ascii=False)

    temp_file.replace(result_path)

    # CSV дополнительно
    csv_path = result_path.with_suffix(".csv")

    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["category", "total"])

        for key, value in result.items():
            writer.writerow([key, value])

    # отчёт
    print(f"Обработано файлов: {total_files}")
    print(f"Успешно: {success_files}")
    print(f"Ошибок: {len(errors)}")

    print("\nСписок ошибок:")
    for error in errors:
        print(error)


if __name__ == "__main__":
    main()
from app.io.csv_reader import CSVReader
from app.io.json_reader import JSONReader


def test_csv_reader(tmp_path):
    file = tmp_path / "test.csv"
    file.write_text(
    "id,amount,category,date\n"
    "1,100,food,2024-01-01\n"
)

    reader = CSVReader()
    result = reader.read(file)

    assert len(result) == 1


def test_json_reader(tmp_path):
    file = tmp_path / "test.json"
    file.write_text(
        '[{"id":"1","amount":"100","category":"food","date":"2024-01-01"}]'
    )

    reader = JSONReader()
    result = reader.read(file)

    assert len(result) == 1
import json
from pathlib import Path

from main import main


def test_main_pipeline(tmp_path):
    data_dir = tmp_path / "data"
    data_dir.mkdir()

    csv_file = data_dir / "test.csv"
    csv_file.write_text(
        "id,amount,category,date\\n"
        "1,100,food,2024-01-01\\n"
        "2,-10,food,2024-01-01\\n"
        "1,200,supply,2024-01-02\\n"
    )

    json_file = data_dir / "test.json"
    json_file.write_text("[]")

    result_file = tmp_path / "result.json"

    main(data_path=data_dir, result_path=result_file)

    assert result_file.exists()

    data = json.loads(result_file.read_text())
    assert data is not None
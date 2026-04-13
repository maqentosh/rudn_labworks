from app.io.csv_reader import CSVReader
from app.io.json_reader import JSONReader


READERS = {
    ".csv": CSVReader(),
    ".json": JSONReader(),
}

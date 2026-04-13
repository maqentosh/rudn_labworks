import pytest


@pytest.fixture
def valid_record():
    return {
        "id": "1",
        "amount": "100",
        "category": "food",
        "date": "2024-01-03",
    }
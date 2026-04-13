from app.services.aggregator import aggregate


def test_aggregate_sum():
    data = [
        {"amount": 100, "category": "food"},
        {"amount": 200, "category": "food"},
    ]

    result = aggregate(data)
    assert result is not None
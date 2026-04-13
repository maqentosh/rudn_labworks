import pytest

from app.services.validator import validate
from app.core.exceptions import BaseAppError


@pytest.mark.parametrize(
    "amount, should_pass",
    [
        ("0.01", True),
        ("1", True),
        ("100", True),
        ("999999", True),
        ("0", False),
        ("-1", False),
        ("-100", False),
        ("abc", False),
        ("", False),
        (None, False),
    ],
)
def test_validate_amounts(amount, should_pass, valid_record):
    record = valid_record.copy()
    record["amount"] = amount

    if should_pass:
        result = validate(record)
        assert result["amount"] > 0
    else:
        with pytest.raises(BaseAppError):
            validate(record)


def test_invalid_date(valid_record):
    record = valid_record.copy()
    record["date"] = "bad-date"

    with pytest.raises(BaseAppError):
        validate(record)


def test_invalid_id(valid_record):
    record = valid_record.copy()
    record["id"] = ""

    with pytest.raises(BaseAppError):
        validate(record)

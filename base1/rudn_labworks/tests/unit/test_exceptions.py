import pytest

from app.services.validator import validate
from app.core.exceptions import BaseAppError


def test_invalid_garbage_input():
    with pytest.raises(BaseAppError):
        validate(None)
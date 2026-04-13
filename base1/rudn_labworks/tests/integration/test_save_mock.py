from unittest.mock import patch

from main import save_result


def test_save_permission_error():
    with patch("builtins.open", side_effect=PermissionError("write denied")):
        save_result({"x": 1}, "result.json")
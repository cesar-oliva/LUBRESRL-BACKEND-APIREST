import pytest

from config.settings import _parse_boolean_setting


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("true", True),
        ("TRUE", True),
        ("1", True),
        ("yes", True),
        ("on", True),
        ("false", False),
        ("False", False),
        ("0", False),
        ("no", False),
        ("off", False),
    ],
)
def test_parse_boolean_setting_values(monkeypatch, value, expected):
    monkeypatch.setenv("TEST_BOOLEAN_SETTING", value)

    assert _parse_boolean_setting("TEST_BOOLEAN_SETTING") is expected


def test_parse_boolean_setting_defaults_to_false(monkeypatch):
    monkeypatch.delenv("TEST_BOOLEAN_SETTING", raising=False)

    assert _parse_boolean_setting("TEST_BOOLEAN_SETTING") is False


def test_parse_boolean_setting_rejects_invalid_values(monkeypatch):
    monkeypatch.setenv("TEST_BOOLEAN_SETTING", "sometimes")

    with pytest.raises(ValueError, match="TEST_BOOLEAN_SETTING"):
        _parse_boolean_setting("TEST_BOOLEAN_SETTING")

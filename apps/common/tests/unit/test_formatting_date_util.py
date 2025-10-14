import pytest
from datetime import date, datetime
from apps.common.utils.formatting_date_util import FormatterDate

def test_format_date_object():
    assert FormatterDate.format_date_to_yyyymmdd(date(2025, 10, 10)) == "20251010"

def test_format_datetime_object():
    assert FormatterDate.format_date_to_yyyymmdd(datetime(2025, 10, 10, 14, 30)) == "20251010"

def test_format_valid_date_string():
    assert FormatterDate.format_date_to_yyyymmdd("2025-10-10") == "20251010"

def test_invalid_string_format_raises_value_error():
    with pytest.raises(ValueError):
        FormatterDate.format_date_to_yyyymmdd("10/10/2025")

def test_invalid_type_raises_type_error():
    with pytest.raises(TypeError):
        FormatterDate.format_date_to_yyyymmdd(123456)
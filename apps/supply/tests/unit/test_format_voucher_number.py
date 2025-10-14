from apps.supply.utils.format_voucher_number_util import format_voucher_number
import pytest

def test_format_voucher_number_valid():
    assert format_voucher_number(4125) == '00004125'
    assert format_voucher_number('3069') == '00003069'
    assert format_voucher_number('00000001') == '00000001'

def test_format_voucher_number_too_long():
    with pytest.raises(ValueError):
        format_voucher_number('123456789')  # 9 digits
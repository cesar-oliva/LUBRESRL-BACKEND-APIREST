import pytest
from datetime import date, timedelta
from decimal import Decimal


# Dummy Tax model
class DummyTax:
    def __init__(self, name, default_tax_rate, start_date, valid_until):
        self.name = name
        self.default_tax_rate = default_tax_rate
        self.start_date = start_date
        self.valid_until = valid_until

    @property
    def is_active(self):
        today = date.today()
        return (self.start_date <= today) and (self.valid_until is None or today <= self.valid_until)


# Dummy Withholding model
class DummyWithholding:
    def __init__(self, name):
        self.name = name


# Dummy SupplierWithholding model
class DummySupplierWithholding:
    def __init__(self, withholding, tax):
        self.withholding = withholding
        self.tax = tax


# Dummy Supplier with a method similar to the real one
class DummySupplier:
    def __init__(self, supplier_withholdings):
        self.supplierwithholding_set = supplier_withholdings

    def get_withholding_tax_rates(self):
        result = []
        for sw in self.supplierwithholding_set:
            tax = sw.tax
            if not tax or not tax.is_active:
                continue
            result.append({
                "retencion": sw.withholding.name,
                "impuesto": tax.name,
                "alicuota": tax.default_tax_rate
            })
        return result


@pytest.mark.parametrize(
    "withholding_name, tax_name, rate, start_offset, end_offset, expected_included",
    [
        # Vigente
        ("Ingresos Brutos", "IIBB BA", Decimal("3.5"), -10, 10, True),
        # Expirado
        ("Ganancias", "RG 830", Decimal("2.0"), -30, -1, False),
    ]
)
def test_dummy_get_withholding_tax_rates(
    withholding_name, tax_name, rate, start_offset, end_offset, expected_included
):
    today = date.today()
    start_date = today + timedelta(days=start_offset)
    end_date = today + timedelta(days=end_offset) if end_offset is not None else None

    tax = DummyTax(name=tax_name, default_tax_rate=rate, start_date=start_date, valid_until=end_date)
    withholding = DummyWithholding(name=withholding_name)
    supplier_withholding = DummySupplierWithholding(withholding=withholding, tax=tax)

    supplier = DummySupplier(supplier_withholdings=[supplier_withholding])

    result = supplier.get_withholding_tax_rates()

    if expected_included:
        assert len(result) == 1
        assert result[0]["retencion"] == withholding_name
        assert result[0]["alicuota"] == rate
        assert result[0]["impuesto"] == tax_name
    else:
        assert result == []
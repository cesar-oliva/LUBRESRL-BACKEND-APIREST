import pytest
from decimal import Decimal
from datetime import date, timedelta

from apps.supply.models import SupplierWithholding, Supplier, Withholding, IncomeTaxRegimen, TaxExemption

@pytest.mark.django_db
class TestGetAppliedTaxRate:

    def setup_method(self):
        self.supplier = Supplier.objects.create(name="Proveedor A", document_number="12345678")
        self.withholding = Withholding.objects.create(name="Retención X")
        self.regimen = IncomeTaxRegimen.objects.create(name="General")

    def test_returns_default_tax_rate_without_exemption(self):
        sw = SupplierWithholding.objects.create(
            supplier=self.supplier,
            withholding=self.withholding,
            income_tax_regimen=self.regimen,
            default_tax_rate=Decimal("10.000"),
            start_date=date.today() - timedelta(days=10),
            valid_until=None,
            tax_exemption=None
        )

        rate = SupplierWithholding.get_applied_tax_rate("12345678", self.withholding, self.regimen)
        assert rate == Decimal("10.000")

    def test_returns_discounted_tax_rate_with_valid_exemption(self):
        exemption = TaxExemption.objects.create(
            exclusion_percentage=Decimal("25.00"),
            exclusion_start_date=date.today() - timedelta(days=5),
            exclusion_expiration_date=date.today() + timedelta(days=5),
        )

        sw = SupplierWithholding.objects.create(
            supplier=self.supplier,
            withholding=self.withholding,
            income_tax_regimen=self.regimen,
            default_tax_rate=Decimal("12.000"),
            start_date=date.today() - timedelta(days=10),
            valid_until=None,
            tax_exemption=exemption
        )

        # Vincular manualmente si hay FK inversa en `TaxExemption`
        exemption.supplier_withholding = sw
        exemption.save()

        rate = SupplierWithholding.get_applied_tax_rate("12345678", self.withholding, self.regimen)
        assert rate == Decimal("9.000")  # 12 - 25% = 9.000

    def test_returns_default_tax_rate_if_exemption_not_valid(self):
        exemption = TaxExemption.objects.create(
            exclusion_percentage=Decimal("50.00"),
            exclusion_start_date=date.today() - timedelta(days=10),
            exclusion_expiration_date=date.today() - timedelta(days=1),
        )

        sw = SupplierWithholding.objects.create(
            supplier=self.supplier,
            withholding=self.withholding,
            income_tax_regimen=self.regimen,
            default_tax_rate=Decimal("8.500"),
            start_date=date.today() - timedelta(days=10),
            valid_until=None,
            tax_exemption=exemption
        )

        exemption.supplier_withholding = sw
        exemption.save()

        rate = SupplierWithholding.get_applied_tax_rate("12345678", self.withholding, self.regimen)
        assert rate == Decimal("8.500")  # Exención no vigente

    def test_returns_zero_if_supplier_not_found(self):
        rate = SupplierWithholding.get_applied_tax_rate("99999999", self.withholding, self.regimen)
        assert rate == Decimal("0.00")

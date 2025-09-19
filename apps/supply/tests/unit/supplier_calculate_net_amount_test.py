import pytest
from decimal import Decimal
from datetime import date, timedelta
from supply.models.supplier_model import Supplier
from supply.models.payment_model import Payment

class DummySupplier(Supplier):
    def __init__(self, withholding_rates):
        # No llamamos a super().__init__ porque no queremos base de datos
        self.withholding_rates = withholding_rates

    def get_withholding_tax_rates(self):
        return self.withholding_rates
    
    def test_calculate_net_amount():
        taxable_base = Decimal('500.00')
        withholding_rates = [
            {"retencion": "IIBB", "impuesto": "Impuesto1", "alicuota": Decimal('3.5')},
            {"retencion": "Ganancias", "impuesto": "Impuesto2", "alicuota": Decimal('2.0')}
        ]
        expected_net_amount = Decimal('527.50')  # 500 * (1 + 0.035 + 0.02)

        payment = Payment()
        payment.taxable_base = taxable_base

        # Asigno DummySupplier que hereda de Supplier (pasará el chequeo de tipo)
        payment.supplier = DummySupplier(withholding_rates)

        net_amount = payment.calculate_net_amount()

        assert net_amount == expected_net_amount
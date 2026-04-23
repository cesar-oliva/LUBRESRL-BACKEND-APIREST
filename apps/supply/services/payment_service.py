from django.db import transaction
from apps.supply.builders.payment_builder import PaymentBuilder


class PaymentService:
    
    # =========================
    # CREA UN PAGO CON SUS RESPECTIVAS RETENCIONES EN LA FUENTE
    # =========================

    @transaction.atomic
    def create_payment(self, supplier_data, payment_data, withholdings_data=None): 
        builder = PaymentBuilder()

        payment = (
            builder
            .with_supplier(supplier_data)
            .with_issue_date(payment_data.issue_date)
            .with_amount(payment_data.amount)
            .with_withholdings(withholdings_data)
            .calculate_taxable_base()
            .calculate_final_amounts()
            .build()
        )

        payment.save()

        return payment
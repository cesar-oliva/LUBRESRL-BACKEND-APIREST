from apps.supply.models.payment_withholding_model import PaymentWithholding


class PaymentService:
    @staticmethod
    def generate_withholdings(payment):
        if not payment.taxable_base:
            return
        
        for withholding in payment.supplier.withholdings.all():
            PaymentWithholding.objects.create(
                payment=payment,
                withholding=withholding,
                amount=payment.taxable_base * withholding.default_tax_rate / 100
            )
        payment.is_processed = True
        payment.save()
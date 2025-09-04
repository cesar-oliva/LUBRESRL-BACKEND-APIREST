from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.supply.models.payment_model import Payment
from apps.supply.models.withholding_model import Withholding

class PaymentWithholding(AbstractAudit):
    
    class Meta:
        app_label = "supply"
        verbose_name = "payment withholding"
        verbose_name_plural = "payment withholdings"
    
    def __str__(self):
        return f"{self.withholding.name} - {self.amount}"
        
    payment = models.ForeignKey(Payment, on_delete=models.CASCADE, related_name="payment_withholdings")
    withholding = models.ForeignKey(Withholding, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    
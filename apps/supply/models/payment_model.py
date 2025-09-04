from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.supply.models.supplier_model import Supplier

class Payment(AbstractAudit):
    
    class Meta:
        app_label = "supply"
        verbose_name = "payment"
        verbose_name_plural = "payments"

    def __str__(self):
        return f"Pago {self.id} - {self.supplier.name}"
    
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE, related_name="payments")
    issue_date = models.DateField(
        verbose_name="fecha de emisión",
        null=True, blank=True
    )
    voucher_number = models.CharField(
        max_length=50,
        verbose_name="número de orden",
        blank=True, null=True
    )
    # Importe antes de aplicar impuestos
    amount = models.DecimalField(
        max_digits=12, decimal_places=2,
        verbose_name="monto total",
        null=True, blank=True
    )
    # Importe antes de aplicar impuestos
    taxable_base = models.DecimalField(
        max_digits=12, decimal_places=2,
        verbose_name="base imponible",
        null=True, blank=True
    )
    # Importe neto después de retenciones/impuestos
    net_amount = models.DecimalField(
        max_digits=12, decimal_places=2,
        verbose_name="importe neto",
        null=True, blank=True
    )
    payment_method = models.CharField(
        max_length=50,
        verbose_name="forma de pago",
        blank=True, null=True
    )
    is_processed = models.BooleanField(default=False)
    
    @property
    def update_net_amount(self):
        total_withholdings = sum(
            w.amount for w in self.payment_withholdings.all()
        )
        self.net_amount = self.amount - total_withholdings
        self.save(update_fields=["net_amount"])
    
    


    



    
 
    
from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.supply.models.withholding_model import Withholding



# Create your models here.
class AbstractTax(AbstractAudit):

    class Meta:
        abstract = True
        app_label = "supply"
        verbose_name = "tax"
        verbose_name_plural = "taxes"


    def __str__(self):
        return "{}".format(self.default_tax_rate)

    withholding = models.ForeignKey(Withholding, on_delete=models.CASCADE, verbose_name="retención",blank=True, null=True)
    default_tax_rate = models.DecimalField(
        default=0.00, max_digits=6, decimal_places=3, verbose_name="alícuota por defecto"
    )
    start_date = models.DateField(verbose_name="vigencia desde", blank=False, null=True)
    valid_until = models.DateField(
        verbose_name="vigente hasta",
        null=True,
        blank=True,
    )

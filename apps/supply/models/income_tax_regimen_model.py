from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.supply.models.withholding_model import Withholding


class IncomeTaxRegimen(AbstractAudit):
    class Meta:
        app_label = "supply"
        verbose_name = "income tax regimen"
        verbose_name_plural = " income tax regimens"

    def __str__(self):
        return f"{self.code_regimen} - {self.description}"
    
    
    withholding = models.ForeignKey(Withholding, on_delete=models.CASCADE, related_name="withholding", verbose_name="retención")
    resolution = models.CharField(max_length=50, verbose_name="resolución",blank=False, null=True)
    code_regimen = models.CharField(max_length=50,primary_key=True, verbose_name="código")
    description = models.CharField(max_length=250, verbose_name="descripción")
    start_date = models.DateField(verbose_name="vigencia desde", blank=False, null=True)
    valid_until = models.DateField(
        verbose_name="vigente hasta",
        null=True,
        blank=True,
    )

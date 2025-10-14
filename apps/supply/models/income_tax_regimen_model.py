from django.db import models
from django.utils import timezone
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.supply.models.withholding_model import Withholding
from apps.supply.enums.tax_condition_choice_enum import TaxConditionChoice


class IncomeTaxRegimen(AbstractAudit):
    class Meta:
        app_label = "supply"
        verbose_name = "income tax regimen"
        verbose_name_plural = " income tax regimens"

    def __str__(self):
        return f"{self.code_regimen} - {self.description}"
    
    
    withholding = models.ForeignKey(Withholding, on_delete=models.CASCADE, related_name="withholding", verbose_name="retención")
    resolution = models.CharField(max_length=50, verbose_name="resolución",default='0')
    code_regimen = models.CharField(max_length=50,primary_key=True, verbose_name="código")
    description = models.CharField(max_length=250, verbose_name="descripción",default='')
 

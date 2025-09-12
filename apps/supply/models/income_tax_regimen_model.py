from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit


class IncomeTaxRegimen(AbstractAudit):
    class Meta:
        app_label = "supply"
        verbose_name = "income tax regimen"
        verbose_name_plural = " income tax regimens"

    def __str__(self):
        return self.description
    
    code_regimen = models.CharField(max_length=50,primary_key=True, verbose_name="código")
    description = models.CharField(max_length=150, verbose_name="descripción")


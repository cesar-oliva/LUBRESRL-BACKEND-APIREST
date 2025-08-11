from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit


# Create your models here.
class Workstation(AbstractAudit):
    class Meta:
        app_label = "enterprise"
        verbose_name = "workstation"
        verbose_name_plural = "workstations"
        ordering = [
            "id",
        ]

    def __str__(self):
        cadena = self.description
        return cadena

    description = models.CharField(
        max_length=50, blank=False, null=False, verbose_name="puesto"
    )

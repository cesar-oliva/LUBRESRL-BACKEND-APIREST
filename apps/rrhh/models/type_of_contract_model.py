from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit


# Create your models here.
class TypeOfContract(AbstractAudit):
    class Meta:
        app_label = "rrhh"
        verbose_name = "type of contract"
        verbose_name_plural = "type of contracts"
        ordering = [
            "id",
        ]

    def __str__(self):
        return f"{self.code} - {self.description}"

    code = models.CharField(
        verbose_name="codigo", max_length=5, blank=False, null=False
    )
    description = models.CharField(
        verbose_name="tipo de contrato",
        max_length=150,
        blank=False,
        null=False,
    )

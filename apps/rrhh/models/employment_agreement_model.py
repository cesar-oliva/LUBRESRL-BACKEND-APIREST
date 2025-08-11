from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit


# Create your models here.
class EmploymentAgreement(AbstractAudit):
    class Meta:
        app_label = "rrhh"
        verbose_name = "employment_agreement"
        verbose_name_plural = "employment_agreements"
        ordering = [
            "id",
        ]

    def __str__(self):
        cadena = self.code
        return cadena

    code = models.CharField(
        verbose_name="code", max_length=12, blank=False, null=False
    )
    description = models.CharField(
        verbose_name="convenio de trabajo",
        max_length=100,
        blank=False,
        null=False,
    )

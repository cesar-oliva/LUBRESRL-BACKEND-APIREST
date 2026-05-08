from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit


# Create your models here.
class BusinessUnit(AbstractAudit):
    class Meta:
        app_label = "enterprise"
        verbose_name = "business_unit"
        verbose_name_plural = "business_units"
        ordering = [
            "id",
        ]

    def __str__(self):
        cadena = self.description
        return cadena

    acronym = models.CharField(
        verbose_name="acrónimo",
        max_length=20,
        unique=True,
        blank=True,
        null=True,
    )
        
    description = models.CharField(
        max_length=50,
        blank=False,
        null=False,
        verbose_name="unidad de negocio",
    )

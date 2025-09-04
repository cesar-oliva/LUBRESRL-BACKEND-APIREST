from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit


# Create your models here.
class Country(AbstractAudit):
    class Meta:
        app_label = "common"
        verbose_name = "country"
        verbose_name_plural = "countries"
        ordering = ["name"]

    def __str__(self):
        return self.name

    name = models.CharField(
        verbose_name="nombre", max_length=40, blank=True, null=True
    )
    full_name = models.CharField(
        verbose_name="nombre completo", max_length=100, blank=True, null=True
    )
    iso_alpha_2 = models.CharField(
        verbose_name="iso alpha-2", max_length=2, blank=True, null=True
    )
    iso_alpha_3 = models.CharField(
        verbose_name="iso alpha-3", max_length=3, blank=True, null=True
    )
    iso_numeric = models.CharField(
        verbose_name="iso numérico", max_length=3, blank=True, null=True
    )

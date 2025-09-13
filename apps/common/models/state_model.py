from django.db import models
from apps.common.models.country_model import Country
from apps.common.abstracts.audit_base_abstract import AbstractAudit


# Create your models here.
class State(AbstractAudit):
    class Meta:
        app_label = "common"
        verbose_name = "state"
        verbose_name_plural = "states"
        ordering = ["name"]

    def __str__(self):
        return self.name

    country = models.ForeignKey(
        Country,
        on_delete=models.CASCADE,
        verbose_name="pais",
        blank=True,
        null=True
    )
    name = models.CharField(
        verbose_name="nombre", max_length=40, blank=True, null=True
    )
    full_name = models.CharField(
        verbose_name="nombre completo", max_length=100, blank=True, null=True
    )
    iso_alpha_2 = models.CharField(
        verbose_name="iso nombre", max_length=100, blank=True, null=True
    )
    iso_numeric = models.CharField(
        verbose_name="iso id", max_length=10, blank=True, null=True
    )

   
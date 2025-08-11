from django.db import models
from apps.common.models.country_model import Country
from apps.common.abstracts.audit_base_abstract import AbstractAudit


# Create your models here.
class State(AbstractAudit):
    class Meta:
        app_label = "common"
        verbose_name = "State"
        verbose_name_plural = "States"
        ordering = ["description"]

    def __str__(self):
        return self.description

    country = models.ForeignKey(
        Country,
        on_delete=models.CASCADE,
        verbose_name="pais",
        blank=True,
        null=True,
    )
    description = models.CharField(
        verbose_name="provincia", max_length=40, blank=False, null=False
    )

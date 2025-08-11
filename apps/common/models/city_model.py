from django.db import models
from apps.common.models.state_model import State
from apps.common.abstracts.audit_base_abstract import AbstractAudit


# Create your models here.
class City(AbstractAudit):
    class Meta:
        app_label = "common"
        verbose_name = "City"
        verbose_name_plural = "Cities"
        ordering = ["description"]

    def __str__(self):
        return self.description

    state = models.ForeignKey(
        State,
        on_delete=models.CASCADE,
        verbose_name="provincia",
        blank=True,
        null=True,
    )
    description = models.CharField(
        verbose_name="departamento", max_length=40, blank=False, null=False
    )

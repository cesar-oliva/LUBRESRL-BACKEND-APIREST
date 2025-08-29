from django.db import models
from apps.common.models.city_model import City
from apps.common.abstracts.audit_base_abstract import AbstractAudit


# Create your models here.
class Town(AbstractAudit):
    class Meta:
        app_label = "common"
        verbose_name = "town"
        verbose_name_plural = "Towns"
        ordering = ["name", "code"]

    def __str__(self):
        return self.name

    city = models.ForeignKey(
        City,
        on_delete=models.CASCADE,
        verbose_name="departamento",
        blank=True,
        null=True,
    )
    code = models.CharField(verbose_name="codigo postal", max_length=10, blank=True, null=True)
    name = models.CharField(
        verbose_name="localidad", max_length=60, blank=True, null=True
    )

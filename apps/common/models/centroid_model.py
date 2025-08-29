from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit


# Create your models here.
class Centroid(AbstractAudit):
    class Meta:
        app_label = "common"
        verbose_name = "Centroid"
        verbose_name_plural = "Centroids"

    def __str__(self):
        return f"Centroid({self.latitude}, {self.longitude})"

    latitude = models.FloatField(
        verbose_name="latitud", blank=False, null=False
    )
    longitude = models.FloatField(
        verbose_name="longitud", blank=False, null=False
    )
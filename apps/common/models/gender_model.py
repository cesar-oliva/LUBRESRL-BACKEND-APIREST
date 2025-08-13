from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit


# Create your models here.
class Gender(AbstractAudit):
    class Meta:
        app_label = "common"
        verbose_name = "gender"
        verbose_name_plural = "genders"
        ordering = [
            "id",
        ]

    def __str__(self):
        cadena = self.description
        return cadena

    description = models.CharField(
        verbose_name="genero",
        max_length=25,
        blank=False,
        null=False,
        unique=True,
    )

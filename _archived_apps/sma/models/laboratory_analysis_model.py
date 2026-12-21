from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit


class LaboratoryAnalysis(AbstractAudit):
    def __str__(self):
        return f"{self.description}"

    class Meta:
        ordering = ["description"]

    description = models.CharField(
        verbose_name="Descripción", max_length=100, unique=True
    )

from django.db import models
from apps.common.abstracts.document_base_abstract import AbstractDocument


class LaboratoryAnalysis(AbstractDocument):
    def __str__(self):
        return f"{self.description}"

    class Meta:
        ordering = ["description"]

    description = models.CharField(
        verbose_name="Descripción", max_length=100, unique=True
    )

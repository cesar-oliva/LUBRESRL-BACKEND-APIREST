from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit


# Create your models here.
class Course(AbstractAudit):
    class Meta:
        app_label = "training"
        verbose_name = "course"
        verbose_name_plural = "courses"
        ordering = [
            "id",
        ]

    def __str__(self):
        return f"{self.title}"

    title = models.CharField(
        verbose_name="titulo", max_length=100, blank=True, null=False
    )
    content = models.TextField(
        verbose_name="contenido", max_length=750, blank=True, null=False
    )

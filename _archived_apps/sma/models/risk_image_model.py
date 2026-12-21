from django.db import models
from apps.sma.models.risk_assessment_model import RiskAssessment
from apps.common.abstracts.audit_base_abstract import AbstractAudit
import uuid
import os


class RiskImage(AbstractAudit):
    class Meta:
        app_label = "sma"
        verbose_name = "risk_Image"
        verbose_name_plural = "risks_Images"
        ordering = ["id"]

    def rename_image_with_guid(instance, file_name):
        ext = file_name.split(".")[-1]
        unique_name = f"{uuid.uuid4()}.{ext}"
        return os.path.join("images/sma", unique_name)

    def __str__(self):
        return f"{self.id}"

    risk_assessment = models.ForeignKey(
        RiskAssessment, related_name="images", on_delete=models.CASCADE
    )
    risk_image = models.ImageField(
        upload_to=rename_image_with_guid, verbose_name="evidencia", blank=True
    )

    def get_file_name(self):
        return os.path.basename(self.risk_image.name)

    get_file_name.short_description = (
        "image"  # Esto le pone un nombre más legible en el admin
    )

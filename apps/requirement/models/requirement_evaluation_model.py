from django.db import models
from django.utils import timezone
from apps.common.utils.media_path_builder_util import MediaPathBuilder
from django.core.exceptions import ValidationError
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from .requirement_regulatory_model import RequirementRegulatory
from apps.requirement.enums.compliance_choice_enum import ComplianceChoice
from apps.enterprise.models.business_unit_model import BusinessUnit


class RequirementEvaluation(AbstractAudit):

    class Meta:
        app_label = "requirement"
        verbose_name = "requirement evaluation"
        verbose_name_plural = "requirement evaluations"
        unique_together = ("requirement_regulatory", "business_unit")

    def __str__(self):
        return f"{self.status}"

    requirement_regulatory = models.OneToOneField(
        RequirementRegulatory,
        on_delete=models.PROTECT,
        related_name="requirement_regulatory",
    )
    business_unit = models.ForeignKey(
        BusinessUnit,
        on_delete=models.PROTECT,
        related_name="enterprise_business_unit",
    )
    evaluation_date = models.DateField(
        default=timezone.now, verbose_name="fecha_evaluación"
    )
    evaluator = models.CharField(
        max_length=255, null=True, blank=True, verbose_name="evaluador"
    )

    observations = models.TextField(verbose_name="descripción")
    status = models.CharField(
        max_length=2,
        choices=ComplianceChoice.choices,
        default=ComplianceChoice.IN_PROGRESS,
        verbose_name="estado_cumplimiento",
    )

    pdf_file = models.FileField(
        verbose_name="evidencia",
        upload_to=MediaPathBuilder(
            base_folder="documents",
            app_name="requirement",
            allowed_extensions=["pdf"],
        ),
        null=True,
        blank=True,
    )

    def clean(self):
        super().clean()
        if self.pdf_file and not self.pdf_file.name.lower().endswith(".pdf"):
            raise ValidationError("El archivo debe tener extensión .pdf")

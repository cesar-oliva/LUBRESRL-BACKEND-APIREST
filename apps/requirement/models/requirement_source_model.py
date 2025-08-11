from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.requirement.models.requirement_authority_model import (
    RequirementAuthority,
)
from apps.common.utils.media_path_builder_util import MediaPathBuilder
from django.core.exceptions import ValidationError


class RequirementSource(AbstractAudit):

    class Meta:
        app_label = "requirement"
        verbose_name = "requirement source"
        verbose_name_plural = "requirement sources"

    def __str__(self):
        return self.name

    name = models.CharField(max_length=100, unique=True, verbose_name="nombre")
    description = models.TextField(verbose_name="descripción")
    requirement_authority = models.ForeignKey(
        RequirementAuthority,
        on_delete=models.PROTECT,
        related_name="requirement_sources",
        verbose_name="autoridad",
    )
    pdf_file = models.FileField(
        verbose_name="evidencia",
        upload_to=MediaPathBuilder(
            base_folder="documents",
            app_name="reqirement",
            allowed_extensions=["pdf"],
        ),
        null=True,
        blank=True,
    )

    def clean(self):
        super().clean()
        if self.pdf_file and not self.pdf_file.name.lower().endswith(".pdf"):
            raise ValidationError("El archivo debe tener extensión .pdf")

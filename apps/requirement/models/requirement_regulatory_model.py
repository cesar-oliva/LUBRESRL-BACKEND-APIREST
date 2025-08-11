from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from .requirement_category_model import RequirementCategory
from .requirement_source_model import RequirementSource


class RequirementRegulatory(AbstractAudit):

    class Meta:
        app_label = "requirement"
        verbose_name = "requirement regulatory"
        verbose_name_plural = "requirement regulatories"

    def __str__(self):
        return f"{self.code or '---'} - {self.requirement_source.name}"

    code = models.CharField(max_length=200, verbose_name="código")
    description = models.TextField(verbose_name="descripción")
    is_mandatory = models.BooleanField(
        default=True, verbose_name="obligatorio"
    )
    requirement_category = models.ForeignKey(
        RequirementCategory, on_delete=models.PROTECT, verbose_name="categoría"
    )
    requirement_source = models.ForeignKey(
        RequirementSource,
        on_delete=models.PROTECT,
        related_name="requirements_source",
        verbose_name="fuente",
    )

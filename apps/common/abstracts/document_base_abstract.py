from django.db import models
from datetime import date
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.enterprise.models.business_unit_model import BusinessUnit
from apps.enterprise.models.department_model import Department
from apps.requirement.models.requirement_regulatory_model import (
    RequirementRegulatory,
)


class AbstractDocument(AbstractAudit):

    class Meta:
        abstract = True
        app_label = "common"
        verbose_name = "document"
        verbose_name_plural = "documents"

    def __str__(self):
        return f"{self.code} - {self.name}"


    business_unit = models.ForeignKey(
        BusinessUnit,
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        verbose_name="Negocio",
    )
    department = models.ForeignKey(
        Department,
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        verbose_name="Departamento",
    )
    requirement_regulatory = models.ForeignKey(
        RequirementRegulatory,
        on_delete=models.CASCADE,
        verbose_name="Requerimiento",
        null=True,
        blank=True,
    )
    
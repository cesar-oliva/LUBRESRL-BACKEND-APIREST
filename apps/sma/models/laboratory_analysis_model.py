from django.db import models
from apps.enterprise.models.department_business_unit_model import (
    DepartmentBusinessUnit,
)
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.enterprise.models.business_unit_model import BusinessUnit
from apps.enterprise.models.department_model import Department


class LaboratoryAnalysis(AbstractAudit):
    def __str__(self):
        return f"{self.description}"

    class Meta:
        ordering = ["description"]

    description = models.CharField(
        verbose_name="Descripción", max_length=100, unique=True
    )

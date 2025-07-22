from django.db import models
from apps.enterprise.models.department_business_unit_model import DepartmentBusinessUnit
from apps.abstract.models.audit_base_model import AbstractAudit
from datetime import date

class LaboratoryAnalysis(AbstractAudit):
    def __str__(self):
        return f"{self.description}"

    class Meta:
        ordering = ['description']
         
    description = models.CharField(verbose_name='Descripción', max_length=100, unique=True)
    department_business_units = models.ManyToManyField(
        DepartmentBusinessUnit,
        through='LaboratoryAnalysisAssignment',  
        related_name='laboratory_analyses',
        verbose_name='Unidades/Departamentos'
    )
  
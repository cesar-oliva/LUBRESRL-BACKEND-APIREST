from django.db import models
from apps.enterprise.models.department_model import Department
from apps.enterprise.models.business_unit_model import BusinessUnit
from apps.abstract.models.audit_base_model import AbstractAudit

# Tabla intermedia entre Department y BusinessUnit
class DepartmentBusinessUnit(AbstractAudit):
    business_unit = models.ForeignKey(BusinessUnit, on_delete=models.CASCADE)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    
    class Meta:
        unique_together = ('department', 'business_unit')  # Garantiza que una relación no se repita

    def __str__(self):
        return f'{self.business_unit} - {self.department}'
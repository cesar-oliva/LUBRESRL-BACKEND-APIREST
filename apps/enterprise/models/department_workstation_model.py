from django.db import models
from apps.enterprise.models.department_model import Department
from apps.enterprise.models.workstation_model import Workstation
from apps.common.abstracts.audit_base_abstract import AbstractAudit


# Tabla intermedia entre Department y Workstation
class DepartmentWorkstation(AbstractAudit):

    class Meta:
        unique_together = (
            "department",
            "workstation",
        )  # Garantiza que una relación no se repita

    def __str__(self):
        return f"{self.department} - {self.workstation}"

    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    workstation = models.ForeignKey(Workstation, on_delete=models.CASCADE)

    # Puedes agregar más campos si lo necesitas, por ejemplo:
    assigned_date = models.DateField(null=True, blank=True)
    usage_type = models.CharField(
        max_length=100, null=True, blank=True
    )  # Tipo de uso (por ejemplo, permanente o temporal)

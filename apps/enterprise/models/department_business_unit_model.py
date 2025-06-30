from django.db import models
from apps.enterprise.models.department_model import Department
from apps.enterprise.models.business_unit_model import BusinessUnit

# Tabla intermedia entre Department y BusinessUnit
class DepartmentBusinessUnit(models.Model):
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    business_unit = models.ForeignKey(BusinessUnit, on_delete=models.CASCADE)
    
    # Puedes agregar más campos aquí si lo necesitas, por ejemplo:
    start_date = models.DateField(null=True, blank=True)
    role = models.CharField(max_length=100, null=True, blank=True)  # Un campo adicional
    
    class Meta:
        unique_together = ('department', 'business_unit')  # Garantiza que una relación no se repita

    def __str__(self):
        return f'{self.department} - {self.business_unit}'
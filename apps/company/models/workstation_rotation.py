from django.db import models
from company.models.business_unit import BusinessUnit
from company.models.workstation import Workstation
from rrhh.models.employee import Employee
from company.models.department import Department
from abstract.models.audit import Audit

# Create your models here.
class WorkstationRotation(Audit):
    class Meta:
        app_label = 'company'
        verbose_name = 'workstationRotation'
        verbose_name_plural = 'workstationRotations'
        ordering = ['id',]

    def __str__(self):
        cadena = (self.id)
        return cadena
    
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    department = models.ForeignKey(Department, on_delete=models.CASCADE,null=True, blank=True)
    workstation = models.ForeignKey(Workstation, on_delete=models.CASCADE)
    business_unit = models.ForeignKey(BusinessUnit, on_delete=models.CASCADE)
    date_start = models.DateField(blank=False, null=False)
    date_end = models.DateField(blank=False, null=False)

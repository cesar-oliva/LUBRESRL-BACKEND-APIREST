from django.db import models
from company.models.businessUnit import BusinessUnit
from company.models.workstation import Workstation
from rrhh.models.employee import Employee
from company.models.department import Department
from abstract.models.audit import Audit

# Create your models here.
class WorkstationRotation(Audit):
    class Meta:
        app_label = 'company'
        verbose_name = 'workstation_rotation'
        verbose_name_plural = 'workstation_rotations'
        ordering = ['id',]

    def __str__(self):
        cadena = str(self.id)
        return cadena
    
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE,verbose_name='empleado',null=True, blank=True)
    business_unit = models.ForeignKey(BusinessUnit, on_delete=models.CASCADE,verbose_name='unidad de negocio')
    department = models.ForeignKey(Department, on_delete=models.CASCADE,verbose_name='area',null=True, blank=True)
    workstation = models.ForeignKey(Workstation, on_delete=models.CASCADE,verbose_name='puesto')
    dateStart = models.DateField(verbose_name='inicio',blank=False, null=False)
    dateEnd = models.DateField(verbose_name='fin',blank=True, null=True)

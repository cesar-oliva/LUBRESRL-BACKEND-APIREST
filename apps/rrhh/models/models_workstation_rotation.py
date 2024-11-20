from django.db import models
from rrhh.models.models_business_unit import BusinessUnit
from rrhh.models.models_workstation import Workstation
from rrhh.models.models_employee import Employee
from rrhh.models.models_departament import Departament

# Create your models here.
class WorkstationRotation(models.Model):
    class Meta:
        app_label = 'rrhh'
        verbose_name = 'workstationRotation'
        verbose_name_plural = 'workstationRotations'
        ordering = ['id',]

    def __str__(self):
        cadena = (self.id)
        return cadena
    
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    departament = models.ForeignKey(Departament, on_delete=models.CASCADE)
    workstation = models.ForeignKey(Workstation, on_delete=models.CASCADE)
    business_unit = models.ForeignKey(BusinessUnit, on_delete=models.CASCADE)
    date_start = models.DateField(blank=False, null=False)
    date_end = models.DateField(blank=False, null=False)
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    is_Active = models.BooleanField(default=True)
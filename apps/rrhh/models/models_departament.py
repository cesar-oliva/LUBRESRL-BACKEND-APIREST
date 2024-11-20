from django.db import models
from rrhh.models.models_business_unit import BusinessUnit
from rrhh.models.models_workstation import Workstation
from rrhh.models.models_employee import Employee

# Create your models here.
class Departament(models.Model):
    class Meta:
        app_label = 'rrhh'
        verbose_name = 'departament'
        verbose_name_plural = 'departaments'
        ordering = ['id',]

    def __str__(self):
        cadena = (self.description)
        return cadena
    
    code = models.CharField(max_length=5,blank=False, null=False, verbose_name='code')
    description = models.CharField(max_length=50,blank=False, null=False, verbose_name='departament')
    business_unit = models.ManyToManyField(BusinessUnit, through='WorkstationRotation', blank=True)
    workstation = models.ManyToManyField(Workstation, through='WorkstationRotation', blank=True)
    employee = models.ManyToManyField(Employee, through='WorkstationRotation', blank=True)
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    is_Active = models.BooleanField(default=True)

    
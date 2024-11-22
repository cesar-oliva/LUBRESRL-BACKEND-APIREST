from django.db import models
from company.models.business_unit import BusinessUnit
from company.models.workstation import Workstation
from rrhh.models.employee import Employee
from abstract.models.audit import Audit

# Create your models here.
class Departament(Audit):
    class Meta:
        app_label = 'company'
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

    
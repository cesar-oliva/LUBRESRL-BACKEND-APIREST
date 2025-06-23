from django.db import models
from apps.enterprise.models.businessUnit import BusinessUnit
from apps.enterprise.models.workstation import Workstation
from apps.rrhh.models.contract import Contract
from apps.abstract.models.audit import Audit

# Create your models here.
class Department(Audit):
    class Meta:
        app_label = 'enterprise'
        verbose_name = 'department'
        verbose_name_plural = 'departments'
        ordering = ['id',]

    def __str__(self):
        cadena = (self.description)
        return cadena
    
    description = models.CharField(max_length=50,blank=False, null=False, verbose_name='area')
    business_unit = models.ManyToManyField(BusinessUnit, verbose_name='unidad de negocio',through='WorkstationRotation', blank=True)
    workstation = models.ManyToManyField(Workstation, verbose_name='puesto',through='WorkstationRotation', blank=True)
    contract = models.ManyToManyField(Contract,verbose_name='contrato', through='WorkstationRotation', blank=True)

    
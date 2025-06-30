from django.db import models
from apps.abstract.models.audit_model import Audit

# Create your models here.
class Workstation(Audit):
    class Meta:
        app_label = 'enterprise'
        verbose_name = 'workstation'
        verbose_name_plural = 'workstations'
        ordering = ['id',]

    def __str__(self):
        cadena = (self.description)
        return cadena
    
    description = models.CharField(max_length=50,blank=False, null=False, verbose_name='puesto')


    
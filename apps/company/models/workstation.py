from django.db import models
from abstract.models.audit import Audit

# Create your models here.
class Workstation(Audit):
    class Meta:
        app_label = 'company'
        verbose_name = 'workstation'
        verbose_name_plural = 'workstations'
        ordering = ['id',]

    def __str__(self):
        cadena = (self.description)
        return cadena
    
    code = models.CharField(max_length=5,blank=False, null=False, verbose_name='code')
    description = models.CharField(max_length=50,blank=False, null=False, verbose_name='workstation')


    
from django.db import models
from abstract.models.audit import Audit

# Create your models here.
class EmploymentAgreement(Audit):
    class Meta:
        app_label = 'rrhh'
        verbose_name = 'employmentAgreement'
        verbose_name_plural = 'employmentAgreements'
        ordering = ['id',]

    def __str__(self):
        cadena = (self.code)
        return cadena
    
    code = models.CharField(max_length=12,blank=False, null=False, verbose_name='code')
    description = models.CharField(max_length=100,blank=False, null=False, verbose_name='description')


from django.db import models
from abstract.models.audit import Audit

# Create your models here.
class SocialSecurity(Audit):
    class Meta:
        app_label = 'rrhh'
        verbose_name = 'socialSecurity'
        verbose_name_plural = 'socialSecurityes'
        ordering = ['id',]

    def __str__(self):
        cadena = (self.code)
        return cadena
    
    code = models.CharField(max_length=6,blank=False, null=False, verbose_name='code')
    description = models.CharField(max_length=50,blank=False, null=False, verbose_name='socialSecurity')


from django.db import models
from apps.abstract.models.audit_model import Audit

# Create your models here.
class Gender(Audit):
    class Meta:
        app_label = 'common'
        verbose_name = 'gender'
        verbose_name_plural = 'genders'
        ordering = ['id',]

    def __str__(self):
        cadena = (self.description)
        return cadena
    
    description = models.CharField(verbose_name='genero',max_length=25,blank=False, null=False)


    
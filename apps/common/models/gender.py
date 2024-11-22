from django.db import models
from abstract.models.audit import Audit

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
    
    code = models.CharField(max_length=5,blank=False, null=False, verbose_name='code')
    description = models.CharField(max_length=25,blank=False, null=False, verbose_name='description')


    
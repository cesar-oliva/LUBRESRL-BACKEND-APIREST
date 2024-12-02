from django.db import models
from common.models.town import Town
from abstract.models.audit import Audit

# Create your models here.
class Company(Audit):
    class Meta:
        app_label = 'company'
        verbose_name = 'company'
        verbose_name_plural = 'companies'
        ordering = ['cuit',]

    def __str__(self):
        cadena = (self.cuit)
        return cadena
    
    cuit = models.CharField(primary_key=True, editable=True, max_length=11)
    name = models.CharField(max_length=190,blank=False, null=False, verbose_name='Name Company')
    street = models.CharField(max_length=40,blank=False, null=False, verbose_name='Street')
    number = models.IntegerField(default=0,blank=True, null=True, verbose_name='Number')
    town = models.ForeignKey(Town, on_delete=models.CASCADE, blank=True, null=True)


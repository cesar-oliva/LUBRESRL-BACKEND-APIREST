from django.db import models
from apps.common.models.town_model import Town
from apps.abstract.models.audit_model import Audit

# Create your models here.
class Enterprise(Audit):
    class Meta:
        app_label = 'enterprise'
        verbose_name = 'enterprise'
        verbose_name_plural = 'Enterprises'
        ordering = ['cuit',]

    def __str__(self):
        return f"{self.name}"
    
    cuit = models.CharField(primary_key=True,verbose_name='cuit', editable=True, max_length=11)
    name = models.CharField(max_length=190,blank=False, null=False, verbose_name='nombre')
    street = models.CharField(max_length=40,blank=False, null=False, verbose_name='dirección')
    number = models.IntegerField(default=0,blank=True, null=True, verbose_name='número')
    town = models.ForeignKey(Town, on_delete=models.CASCADE, verbose_name='localidad',blank=True, null=True)



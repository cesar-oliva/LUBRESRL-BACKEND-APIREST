from django.db import models
from abstract.models.audit import Audit
from common.models.town import Town



# Create your models here.
class Address(Audit):
    class Meta:
        app_label = 'common'
        verbose_name = 'address'
        verbose_name_plural = 'addresses'
        ordering = ['id',]

    def __str__(self):
        cadena = (self.street)
        return cadena
    
    street = models.CharField(max_length=50,blank=True, null=False, verbose_name='street')
    number = models.CharField(max_length=10, blank=True, null=True, verbose_name='number')
    town = models.ForeignKey(Town, on_delete=models.CASCADE, blank=True, null=True)
from django.db import models
from rrhh.models.employee import Employee
from common.models.audit import Audit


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
    
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    street = models.CharField(max_length=50,blank=True, null=False, verbose_name='street')
    number = models.CharField(max_length=10, blank=True, null=True, verbose_name='number')
from django.db import models
from rrhh.models.models_employee import Employee


# Create your models here.
class Address(models.Model):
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
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    is_Active = models.BooleanField(default=True)
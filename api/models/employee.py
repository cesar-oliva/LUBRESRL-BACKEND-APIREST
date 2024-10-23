from django.db import models
from api.models.person import Person

# Create your models here.
class Employee(Person):
    class Meta:
        app_label = 'api'
        verbose_name = 'employee'
        verbose_name_plural = 'employees'
        ordering = ['cuil',]

    def __str__(self):
        cadena = (self.cuil)
        return cadena
    
    cuil = models.CharField(editable=True, max_length=11)
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    status = models.BooleanField(default=False)
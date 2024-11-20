from django.db import models
from rrhh.models.models_employee import Employee


# Create your models here.
class Vacation(models.Model):
    class Meta:
        app_label = 'rrhh'
        verbose_name = 'vacation'
        verbose_name_plural = 'vacations'
        ordering = ['id',]

    def __str__(self):
        cadena = (self.id)
        return str(cadena)
    
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    period = models.CharField(max_length=4,blank=True, null=False, verbose_name='period')
    available_day= models.IntegerField(default=0, blank=True, null=True, verbose_name='available day')
    pending_day= models.IntegerField(default=0, blank=True, null=True, verbose_name='pending day')
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    is_Active = models.BooleanField(default=True)
    
    

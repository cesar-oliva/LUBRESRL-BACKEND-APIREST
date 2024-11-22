from django.db import models
from rrhh.models.employee import Employee
from abstract.models.audit import Audit


# Create your models here.
class Vacation(Audit):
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
   
    
    

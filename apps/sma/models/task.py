from django.db import models
from abstract.models.audit import Audit
from rrhh.models.employee import Employee
from sma.models.riskAnalysis import RiskAnalysis

# Create your models here.
class Task(Audit):
    class Meta:
        app_label = 'sma'
        verbose_name = 'task'
        verbose_name_plural = 'tasks'
        ordering = ['id',]

    def __str__(self):
        cadena = (self.id)
        return str(cadena)
    
    status= [('R', 'Realizado'), ('P', 'Pendiente')]
    
    description = models.CharField(verbose_name='Descripción', max_length=100,blank=False, null=False)
    TaskImage = models.ImageField(upload_to='imagenes/')
    observations = models.CharField(verbose_name='Observaciones', max_length=200,blank=False, null=False)
    statusTask = models.CharField(verbose_name='Estado', max_length=1, choices=status, default='P', blank=True, null=False)
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    riskAnalysis = models.ForeignKey(RiskAnalysis, on_delete=models.CASCADE, verbose_name='Tarea a Realizar')
    dateClosingTask = models.DateField(verbose_name='Fecha de Cierre', blank=False, null=True)
from django.db import models
from abstract.models.audit import Audit
from rrhh.models.employee import Employee
from sma.models.riskAnalysis import RiskAnalysis

# Create your models here.
class TaskToDo(Audit):
    class Meta:
        app_label = 'sma'
        verbose_name = 'tasktodo'
        verbose_name_plural = 'taskstodo'
        ordering = ['id',]

    def __str__(self):
        cadena = (self.description)
        return str(cadena)
    
    status= [('F', 'Finalizada'),('E', 'En curso'), ('P', 'Pendiente')]
    
    riskAnalysis = models.ForeignKey(RiskAnalysis, on_delete=models.CASCADE, verbose_name='riesgo')
    description = models.CharField(verbose_name='descripción', max_length=100,blank=False, null=False)
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, verbose_name='responsable de la tarea', blank=False, null=False)
    statusTask = models.CharField(verbose_name='estado', max_length=1, choices=status, default='P', blank=False, null=False)
    
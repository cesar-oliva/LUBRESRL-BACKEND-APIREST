from django.db import models
from abstract.models.audit import Audit
from rrhh.models.employee import Employee
from sma.models.solutionPlanning import SolutionPlanning
from django.db import models

class ExecutionControl(Audit):
    class Meta:
        app_label = 'sma'
        verbose_name = 'executionControl'
        verbose_name_plural = 'executionControls'
        ordering = ['id']
    
    RESIDUAL_CHOICES = [
        ('A', 'Alto'), 
        ('M', 'Medio'), 
        ('B', 'Bajo')
    ]
    ACTION_CHOICES = [
        ('A', 'Aceptable'), 
        ('N', 'No Aceptable')
    ]
    
    def __str__(self):
        return str(self.id)
     
    solutionPlanning = models.ForeignKey(SolutionPlanning, on_delete=models.CASCADE, verbose_name='Planeación', null=True, blank=True)
    dateOfControl = models.DateField(verbose_name='Fecha de Control', blank=False, null=True)
    effectivenessOfAction = models.CharField(verbose_name='Efectividad de Acción', max_length=1, choices=ACTION_CHOICES, default='A', blank=True, null=False)
    residualRiskLevel = models.CharField(verbose_name='Riesgo Residual', max_length=1, choices=RESIDUAL_CHOICES, default='B', blank=True, null=False)
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, verbose_name='Responsable', null=True, blank=True)
    dateClosingControl = models.DateField(verbose_name='Fecha de Cierre', blank=False, null=True)
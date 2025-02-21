from django.db import models
from abstract.models.audit import Audit
from sma.models.task import Task
from sma.models.riskAnalysis import RiskAnalysis
from rrhh.models.employee import Employee
from django.db import models

class SolutionPlanning(Audit):
    class Meta:
        app_label = 'sma'
        verbose_name = 'solutionPlanning'
        verbose_name_plural = 'solutionPlannings'
        ordering = ['id']
    
    def __str__(self):
        return str(self.id)
     
    riskAnalysis = models.ForeignKey(RiskAnalysis, on_delete=models.CASCADE, verbose_name='Riesgo',null=True, blank=True)
    taskList = models.ForeignKey(Task, on_delete=models.CASCADE)
    dateOfImplementation = models.DateField(verbose_name='Fecha de Implementación', blank=False, null=True)
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, verbose_name='Responsable',null=True, blank=True)
    #externalResponsibleImplementation = models.ForeignKey(proveedor.Proveedor, on_delete=models.CASCADE,verbose_name='Responsable Externo')
    dateClosingPlanning = models.DateField(verbose_name='Fecha de Cierre Implementación', blank=False, null=True)
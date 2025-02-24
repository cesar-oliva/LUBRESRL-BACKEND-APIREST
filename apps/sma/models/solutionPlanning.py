from django.db import models
from abstract.models.audit import Audit
from sma.models.taskToDo import TaskToDo
from sma.models.riskAnalysis import RiskAnalysis
from rrhh.models.employee import Employee
import uuid
import os

class SolutionPlanning(Audit):
    class Meta:
        app_label = 'sma'
        verbose_name = 'solutionPlanning'
        verbose_name_plural = 'solutionPlannings'
        ordering = ['id']
    
    def renameImageWithGuid(instance, filename):
        ext = filename.split('.')[-1]
        unique_name = f"{uuid.uuid4()}.{ext}"
        return os.path.join('images/sma', unique_name)

    def __str__(self):
        return str(self.observations)
     
    task = models.ForeignKey(TaskToDo, on_delete=models.CASCADE,verbose_name='tarea', null=True, blank=True)
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, verbose_name='responsable',null=True, blank=True)
    #externalResponsibleImplementation = models.ForeignKey(proveedor.Proveedor, on_delete=models.CASCADE,verbose_name='Responsable Externo')
    taskImage = models.ImageField(upload_to=renameImageWithGuid,verbose_name='evidencia',blank=True)
    observations = models.TextField(verbose_name='trabajo realizado', max_length=200,blank=False, null=False) 
    dateClosingPlanning = models.DateField(verbose_name='cierre', blank=False, null=True)
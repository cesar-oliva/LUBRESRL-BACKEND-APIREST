from django.db import models
from datetime import datetime, date
from abstract.models.audit import Audit
from company.models.company import Company
from rrhh.models.employee import Employee
from sma.models.task import Task

# Create your models here.
class Risk(Audit):
    class Meta:
        app_label = 'sma'
        verbose_name = 'risk'
        verbose_name_plural = 'risks'
        ordering = ['id',]

    def __str__(self):
        cadena = (self.id)
        return str(cadena)
    
    risk = [('AI', 'Acto Inseguro'), ('CI', 'Condición Insegura')]
    level = [('A', 'Alto'), ('M', 'Medio'), ('B', 'Bajo')]
    residual = [('A', 'Alto'), ('M', 'Medio'), ('B', 'Bajo')]
    audit = [('AI', 'Auditoria Interna'), ('AE', 'Auditoria Externa')]
    impact = [('IB', 'Impacto Bajo'), ('IM', 'Impacto Moderado'), ('IA', 'Impacto Alto'), ('IC', 'Impacto Crítico')]
    action= [('A', 'Aceptable'), ('N', 'No Aceptable')]
    
    """ levantamiento del Riesgo """
    
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    dateOfDiscovery = models.DateField(verbose_name='Fecha de Levantamiento', blank=False, null=True)
    description = models.CharField(verbose_name='Descripción', max_length=200,blank=False, null=False)
    typeOfRisk = models.CharField(verbose_name='Tipo de Riesgo', max_length=2, choices=risk, default='CI', blank=True, null=False)
    riskLevel = models.CharField(verbose_name='Nivel de Riesgo', max_length=1, choices=level, default='B', blank=True, null=False)
    riskImage = models.ImageField(upload_to='imagenes/')
    riskLocation = models.CharField(verbose_name='Ubicación del Riesgo',max_length=50,blank=False, null=False)
    origin = models.CharField(verbose_name='Origen', max_length=2, choices=audit, default='AI', blank=True, null=False)
    observations = models.CharField(verbose_name='Observaciones', max_length=200,blank=False, null=False)
    #employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
  
    """ analisis del Riesgo """
        
    dateOfReviewed = models.DateField(verbose_name='Fecha de Revisión', blank=False, null=True)
    identifiedRoot = models.CharField(verbose_name='Causa Raiz', max_length=200,blank=False, null=False)
    methodUsed = models.CharField(verbose_name='Metodo de Analisis', max_length=50,blank=False, null=False)
    potencialImpact = models.CharField(verbose_name='Impacto Potencial', max_length=2, choices=impact, default='IB', blank=True, null=False)
    recommendations = models.CharField(verbose_name='Descripción', max_length=200,blank=False, null=False)
    #analyst = models.ForeignKey(Employee, on_delete=models.CASCADE)
    dateClosingAnalisis = models.DateField(verbose_name='Fecha de Cierre Analisis', blank=False, null=True)
    
    """ Planificación de solución """
    taskList = models.ForeignKey(Task, on_delete=models.CASCADE)
    dateOfImplementation = models.DateField(verbose_name='Fecha de Implementación', blank=False, null=True)
    ##internalResponsibleImplementation = models.ForeignKey(Employee, on_delete=models.CASCADE)
    #externalResponsibleImplementation = models.ForeignKey(proveedor.Proveedor, on_delete=models.CASCADE)
    dateClosingPlanning = models.DateField(verbose_name='Fecha de Cierre Implementación', blank=False, null=True)

    """ Control de tareas """
    dateOfControl = models.DateField(verbose_name='Fecha de Control', blank=False, null=True)
    effectivenessOfAction = models.CharField(verbose_name='Efectividad de Acción', max_length=1, choices=action, default='B', blank=True, null=False)
    residualRiskLevel = models.CharField(verbose_name='Riesgo Residual', max_length=1, choices=residual, default='B', blank=True, null=False)
    #controlManager = models.ForeignKey(Employee, on_delete=models.CASCADE)
    dateClosingControl = models.DateField(verbose_name='Fecha de Cierre', blank=False, null=True)
    
    """ Cierre total """
    dateClosingRisk = models.DateField(verbose_name='Fecha de Cierre', blank=False, null=True)
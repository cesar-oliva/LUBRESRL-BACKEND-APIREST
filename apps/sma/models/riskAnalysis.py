from django.db import models
from abstract.models.audit import Audit
from rrhh.models.employee import Employee
from sma.models.riskAssessment import RiskAssessment
from django.db import models

class RiskAnalysis(Audit):
    class Meta:
        app_label = 'sma'
        verbose_name = 'riskAnalysis'
        verbose_name_plural = 'risksAnalysis'
        ordering = ['id']

    IMPACT_CHOICES = [
        ('IB', 'Impacto Bajo'), 
        ('IM', 'Impacto Moderado'), 
        ('IA', 'Impacto Alto'), 
        ('IC', 'Impacto Crítico')
    ]
    
    def __str__(self):
        return str(self.id)
   
    riskAssessment = models.ForeignKey(RiskAssessment, on_delete=models.CASCADE, verbose_name='Riesgo',null=True, blank=True)
    dateOfReviewed = models.DateField(verbose_name='Fecha de Revisión', blank=False, null=True)
    identifiedRoot = models.TextField(verbose_name='Causa Raiz', max_length=200,blank=False, null=False)
    methodUsed = models.CharField(verbose_name='Metodo de Analisis', max_length=50,blank=False, null=False)
    potencialImpact = models.CharField(verbose_name='Impacto Potencial', max_length=2, choices=IMPACT_CHOICES, default='IB', blank=True, null=False)
    recommendations = models.TextField(verbose_name='Descripción', max_length=200,blank=False, null=False)
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, verbose_name='Responsable',null=True, blank=True)
    dateClosingAnalisis = models.DateField(verbose_name='Fecha de Cierre Analisis', blank=False, null=True)
    
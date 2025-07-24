from django.db import models
from apps.sma.models.laboratory_analysis_assignment_model import LaboratoryAnalysisAssignment
from apps.report.abstracts.report_base_abstract import AbstractReport



class AnalysisLaboratoryReport(AbstractReport):
      
    class Meta:
        app_label = 'report'
        verbose_name = "analysis laboratory report"
        verbose_name_plural = "analysis laboratory reports"
        ordering = ['supply']
        
    def __str__(self):
        return f" - {self.approval}"
    
    laboratory_analysis = models.ForeignKey(
        LaboratoryAnalysisAssignment,
        on_delete=models.PROTECT,
        related_name='inspections'
    )
   

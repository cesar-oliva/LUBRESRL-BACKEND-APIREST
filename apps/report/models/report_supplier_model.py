from django.db import models
from apps.sma.models.laboratory_analysis_assignment_model import LaboratoryAnalysisAssignment
from apps.report.abstracts.report_base_abstract import AbstractReport
from apps.supply.models.supplier_model import Supplier


class ReportSupplier(models.Model):
      
    class Meta:
        app_label = 'report'
        verbose_name = "report supplier"
        verbose_name_plural = "reports suppliers"
        unique_together = ('report', 'supplier')
        ordering = ['supply']
        
    def __str__(self):
        return f" - {self.supplier.name} - {self.report.approval}"
    
    report = models.ForeignKey(AbstractReport, on_delete=models.CASCADE)
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE)

    
   

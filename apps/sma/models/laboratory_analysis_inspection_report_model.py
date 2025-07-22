from django.db import models
from .laboratory_analysis_assignment_model import LaboratoryAnalysisAssignment
from apps.supply.models.supplier_model import Supplier
from apps.abstract.models.report_base_model import AbstractReport
from apps.common.utils.media_path_builder_util import MediaPathBuilder
from django.core.exceptions import ValidationError


class LaboratoryAnalysisInspectionReport(AbstractReport):
    
    def __str__(self):
        return f" - {self.result}"

    class Meta:
        ordering = ['supply']

    laboratory_analysis = models.ForeignKey(
        LaboratoryAnalysisAssignment,
        on_delete=models.CASCADE,
        related_name='inspections'
    )
    supply = models.ForeignKey(
        Supplier, 
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='laboratory_supply'
    )
    pdf_file = models.FileField(verbose_name='evidencia',
                            upload_to=MediaPathBuilder(
                            base_folder="documents",
                            app_name="sma",
                            allowed_extensions=["pdf"]
                        ),null=True,blank=True)

    def clean(self):
        super().clean()
        if self.pdf_file and not self.pdf_file.name.lower().endswith('.pdf'):
            raise ValidationError("El archivo debe tener extensión .pdf")


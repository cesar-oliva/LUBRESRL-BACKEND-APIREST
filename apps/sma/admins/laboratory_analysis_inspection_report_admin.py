from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin, StackedInline, TabularInline
from apps.sma.models.laboratory_analysis_inspection_report_model import LaboratoryAnalysisInspectionReport
from django.utils.html import format_html
from apps.common.utils.pdf_link import pdf_link


@admin.register(LaboratoryAnalysisInspectionReport)
class LaboratoryAnalysisInspectionReportAdmin(ImportExportModelAdmin, ModelAdmin):
     list_display = ('supply','notes','expiration_date','result','pdf_link_display')

     class Media:
        css = {
            'all': ('fontawesome/css/all.min.css',)
        }

     def pdf_link_display(self, obj):
        return pdf_link(obj.pdf_file) 

     pdf_link_display.short_description = "PDF"



  
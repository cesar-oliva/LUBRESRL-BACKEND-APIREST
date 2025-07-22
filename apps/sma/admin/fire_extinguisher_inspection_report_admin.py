from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin, StackedInline, TabularInline
from apps.sma.models.fire_extinguisher_inspection_report_model import FireExtinguisherInspectionReport
from django.utils.html import format_html



@admin.register(FireExtinguisherInspectionReport)
class FireExtinguisherInspectionReportAdmin(ImportExportModelAdmin, ModelAdmin):
     list_display = ('supply','notes','expiration_date','result')

    

  
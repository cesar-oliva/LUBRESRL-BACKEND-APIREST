from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin, StackedInline, TabularInline
from apps.sma.models.laboratory_analysis_model import LaboratoryAnalysis
from apps.sma.resources.laboratory_analysis_resource import (
    LaboratoryAnalysisResource,
)


@admin.register(LaboratoryAnalysis)
class LaboratoryAnalysisAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [LaboratoryAnalysisResource]
    list_display = ("id", "description", "requirement_regulatory")

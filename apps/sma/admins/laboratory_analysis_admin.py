from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin, StackedInline, TabularInline
from apps.sma.models.laboratory_analysis_model import LaboratoryAnalysis
from apps.sma.resources.laboratory_analysis_resource import (
    LaboratoryAnalysisResource,
)
from apps.requirement.models.evidence_analysis_laboratory_model import (
    LaboratoryAnalysisEvidence,
)


# Inline para evaluations
class LaboratoryAnalysisEvidenceInline(StackedInline):
    model = LaboratoryAnalysisEvidence
    extra = 0
    show_change_link = True
    list_display = [
        "sampling_point",
        "usage",
        "water_supply_system",
        "validity_in_days",
        "expiration_date",
        "latest_pdf",
        "status_colored",
    ]

    readonly_fields = ("creation_date", "updated_date")


@admin.register(LaboratoryAnalysis)
class LaboratoryAnalysisAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [LaboratoryAnalysisResource]
    list_display = ("id", "description", "requirement_regulatory")
    inlines = [LaboratoryAnalysisEvidenceInline]

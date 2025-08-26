import os
from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from django.utils.safestring import mark_safe
from unfold.admin import ModelAdmin
from unfold.admin import StackedInline
from apps.sma.resources.risk_assessment_resource import RiskAssessmentResource
from apps.sma.models.risk_assessment_model import RiskAssessment
from apps.sma.models.risk_image_model import RiskImage


class RiskImageInline(StackedInline):
    model = RiskImage
    extra = (
        1  # Esto define cuántos formularios vacíos se mostrarán por defecto
    )


@admin.register(RiskAssessment)
class RiskAssessmentAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [RiskAssessmentResource]
    list_display = (
        "date_of_discovery",
        #"enterprise",
        "type_of_risk",
        "description",
        "risk_level",
        "employee",
        "is_active",
    )  # muestra los campos en admin
    inlines = [RiskImageInline]

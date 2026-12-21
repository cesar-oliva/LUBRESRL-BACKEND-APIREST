from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from unfold.admin import StackedInline
from apps.sma.resources.risk_analysis_resource import RiskAnalysisResource
from apps.sma.models.risk_analysis_model import RiskAnalysis
from apps.sma.models.task_to_do_model import TaskToDo


class TaskToDoInline(StackedInline):
    model = TaskToDo
    extra = 0
    field = ("description", "employee")


@admin.register(RiskAnalysis)
class RiskAnalysisAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [RiskAnalysisResource]
    inlines = [TaskToDoInline]
    list_display = (
        "risk_assessment",
        "date_of_reviewed",
        "method_used",
        "potencial_impact",
        "employee",
        "is_active",
    )  # muestra los campos en admin

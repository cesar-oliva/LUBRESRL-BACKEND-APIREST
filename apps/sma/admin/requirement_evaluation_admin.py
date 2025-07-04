from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from apps.sma.models.requirement_evaluation_model import RequirementEvaluation
from apps.sma.resources.requirement_evaluation_resource import RequirementEvaluationResource

@admin.register(RequirementEvaluation)
class RequirementEvaluationAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [RequirementEvaluationResource]
    list_display = (
        'id',
        'requirement',
        'process_area',
        'get_status_display',
        'evaluator',
        'evaluation_date',
        'is_active',
    )
    list_filter = (
        'status',  # ✅ Este sí es un campo del modelo
        'process_area',  # ✅ También es un FK del modelo
        'requirement',   # ✅ Se puede filtrar por este también
    )
    search_fields = ('evaluator', 'requirement__name', 'observations')

    def get_status_display(self, obj):
        return obj.get_status_display()
    get_status_display.short_description = "Compliance Status"
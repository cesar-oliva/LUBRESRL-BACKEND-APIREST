from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin, StackedInline
from apps.requirement.models.requirement_evaluation_model import (
    RequirementEvaluation,
)
from apps.requirement.resources.requirement_evaluation_resource import (
    RequirementEvaluationResource,
)


@admin.register(RequirementEvaluation)
class RequirementAuthorityAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [RequirementEvaluationResource]
    list_display = (
        "id",
        "requirement_regulatory",
        "business_unit",
        "evaluation_date",
        "evaluator",
        "observations",
        "status",
    )
    search_fields = ("evaluator",)

from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin

from apps.sma.models.requirement_model import Requirement
from apps.sma.models.requirement_evaluation_model import RequirementEvaluation
from apps.sma.models.requirement_category_model import RequirementCategory

# Inline para evaluations
class RequirementEvaluationInline(admin.TabularInline):
    model = RequirementEvaluation
    extra = 0
    fields = ('compliance', 'justification', 'evaluation_date')
    readonly_fields = ('creation_date', 'updated_date')
    show_change_link = True


@admin.register(Requirement)
class RequirementAdmin(ImportExportModelAdmin, ModelAdmin):
    list_display = ('id', 'name', 'responsible', 'area', 'is_active')
    list_filter = ('is_active', 'area', 'responsible')
    search_fields = ('name', 'requirement_category__name')
    inlines = [RequirementEvaluationInline]


@admin.register(RequirementCategory)
class RequirementCategoryAdmin(ImportExportModelAdmin, ModelAdmin):
    list_display = ('id', 'name', 'standard')
    search_fields = ('name',)
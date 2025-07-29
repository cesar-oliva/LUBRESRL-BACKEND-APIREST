from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin

from apps.requirement.models.requirement_regulatory_model import RequirementRegulatory
from apps.requirement.models.requirement_evaluation_model import RequirementEvaluation
from apps.requirement.models.requirement_category_model import RequirementCategory

# Inline para evaluations
class RequirementEvaluationInline(admin.TabularInline):
    model = RequirementEvaluation
    extra = 0
    fields = ('evaluation_date')
    readonly_fields = ('creation_date', 'updated_date')
    show_change_link = True
    

@admin.register(RequirementRegulatory)
class RequirementRegulatoryAdmin(ImportExportModelAdmin, ModelAdmin):
    list_display = ('id', 'category', 'source','code', 'description', 'is_active')
    list_filter = ('is_active', 'category', 'source')
    search_fields = ('source',)
    inlines = [RequirementEvaluationInline]


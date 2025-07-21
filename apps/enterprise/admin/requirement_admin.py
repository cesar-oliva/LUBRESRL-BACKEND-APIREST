from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin

from apps.enterprise.models.requirement_model import Requirement
from apps.enterprise.models.requirement_evaluation_model import RequirementEvaluation
from apps.enterprise.models.requirement_category_model import RequirementCategory

# Inline para evaluations
class RequirementEvaluationInline(admin.TabularInline):
    model = RequirementEvaluation
    extra = 0
    fields = ('process_area', 'evaluation_date')
    readonly_fields = ('creation_date', 'updated_date')
    show_change_link = True
    

@admin.register(Requirement)
class RequirementAdmin(ImportExportModelAdmin, ModelAdmin):
    list_display = ('id', 'category', 'source','code', 'description', 'is_active')
    list_filter = ('is_active', 'category', 'source')
    search_fields = ('source',)
    inlines = [RequirementEvaluationInline]


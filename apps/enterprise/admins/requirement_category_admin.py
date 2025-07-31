from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from apps.enterprise.models.requirement_category_model import RequirementCategory
from apps.enterprise.resources.requirement_category_resource import RequirementCategoryResource

@admin.register(RequirementCategory)
class RequirementCategoryAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [RequirementCategoryResource]
    list_display = ("id","name","description")
    search_fields = ("name",)
    

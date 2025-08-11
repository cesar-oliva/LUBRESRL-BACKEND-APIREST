from django.contrib import admin
from apps.enterprise.models.department_model import Department

from apps.enterprise.resources.department_resource import DepartmentResource
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin


@admin.register(Department)
class DepartmentAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [DepartmentResource]
    list_display = ("id", "description", "is_active")

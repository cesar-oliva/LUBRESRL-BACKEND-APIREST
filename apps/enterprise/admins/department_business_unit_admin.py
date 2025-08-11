from django.contrib import admin
from apps.enterprise.models.department_business_unit_model import (
    DepartmentBusinessUnit,
)
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin


@admin.register(DepartmentBusinessUnit)
class DepartmentBusinessUnitAdmin(ImportExportModelAdmin, ModelAdmin):
    list_display = ("id", "business_unit", "department")
    search_fields = ("business_unit__description", "department__description")
    list_filter = ("business_unit", "department")

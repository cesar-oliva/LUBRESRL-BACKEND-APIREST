from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin, StackedInline, TabularInline
from apps.maintenance.models.equipment_model import Equipment


@admin.register(Equipment)
class EquipmentAdmin(ImportExportModelAdmin, ModelAdmin):
    list_display = (
        "status",
        "criticality",
        "location",
        "category",
        "brand",
        "model",
        "serial_number",
        "notes",
    )


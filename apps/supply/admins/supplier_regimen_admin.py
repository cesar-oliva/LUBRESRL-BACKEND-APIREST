from django.contrib import admin
from apps.supply.models.supplier_regimen_model import SupplierRegimen
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin


@admin.register(SupplierRegimen)
class SupplierRegimenAdmin(ImportExportModelAdmin, ModelAdmin):
    list_display = ("supplier","is_active")



from django.contrib import admin
from apps.supply.models.supplier_withholding_model import SupplierWithholding
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin


@admin.register(SupplierWithholding)
class SupplierWithholdingAdmin(ImportExportModelAdmin, ModelAdmin):
    list_display = ("supplier","withholding","applied_tax_rate","creation_date","valid_until","is_active")

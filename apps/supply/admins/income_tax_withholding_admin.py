from django.contrib import admin
from apps.supply.models.income_tax_withholding_model import IncomeTaxWithholding
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin


@admin.register(IncomeTaxWithholding)
class IncomeTaxWithholdingAdmin(ImportExportModelAdmin, ModelAdmin):
    list_display = ("exclusion_percentage", "is_active")
from django.contrib import admin
from apps.supply.models.gross_income_tax_withholding_model import GrossIncomeTaxWithholding
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin


@admin.register(GrossIncomeTaxWithholding)
class GrossIncomeTaxWithholdingAdmin(ImportExportModelAdmin, ModelAdmin):
    list_display = ("number_receipt", "is_active")
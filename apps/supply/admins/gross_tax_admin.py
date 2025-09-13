from django.contrib import admin
from apps.supply.models.gross_tax_model import GrossTax
from apps.supply.resources.gross_tax_resource import GrossTaxResource
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin


@admin.register(GrossTax)
class GrossTaxAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [GrossTaxResource]
    list_display = ("id","withholding","supplier","tax_payer","start_date","valid_until")

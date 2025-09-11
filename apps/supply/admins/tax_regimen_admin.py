from django.contrib import admin
from apps.supply.models.tax_regimen_model import TaxRegimen
from apps.supply.resources.tax_regimen_resource import TaxRegimenResource
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin


@admin.register(TaxRegimen)
class TaxRegimenAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [TaxRegimenResource]
    list_display = ("id","code_regimen","description","exclusion_value", "is_active")

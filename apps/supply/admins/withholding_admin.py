from django.contrib import admin
from apps.supply.models.withholding_model import Withholding
from import_export.admin import ImportExportModelAdmin
from apps.supply.resources.withholding_resource import WithholdingResource
from unfold.admin import ModelAdmin


@admin.register(Withholding)
class WithholdingAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_class = WithholdingResource
    list_display = ("tax_code", "name", "default_tax_rate", "is_active")


    
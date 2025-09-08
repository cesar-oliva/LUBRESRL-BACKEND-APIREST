from django.contrib import admin
from apps.supply.models.withholding_model import Withholding
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin


@admin.register(Withholding)
class WithholdingAdmin(ImportExportModelAdmin, ModelAdmin):
    list_display = ("tax_code","name", "default_tax_rate","start_date","valid_until","is_active")


    
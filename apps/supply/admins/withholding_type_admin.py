from django.contrib import admin
from apps.supply.models.withholding_type_model import WithholdingType
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin


@admin.register(WithholdingType)
class WithholdingTypeAdmin(ImportExportModelAdmin, ModelAdmin):
    list_display = ("name", "is_active")

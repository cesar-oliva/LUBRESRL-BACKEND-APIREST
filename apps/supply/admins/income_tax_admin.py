from django.contrib import admin
from apps.supply.models.income_tax_model import IncomeTax
from apps.supply.resources.income_tax_resource import IncomeTaxResource
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin


@admin.register(IncomeTax)
class IncomeTaxAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [IncomeTaxResource]
    list_display = ("id", "code_regimen", "tax_condition","default_tax_rate","start_date","valid_until","amount_not_subject")

from django.contrib import admin
from apps.supply.models.income_tax_regimen_model import IncomeTaxRegimen
from apps.supply.models.income_tax_model import IncomeTax
from apps.supply.resources.income_tax_regimen_resource import IncomeTaxRegimenResource
from import_export.admin import ImportExportModelAdmin
from unfold.admin import (ModelAdmin, StackedInline)


class IncomeTaxInline(StackedInline):
    model = IncomeTax
    extra = 0
    fields = ("id", "code_regimen", "tax_condition","default_tax_rate","start_date","valid_until","amount_not_subject")

@admin.register(IncomeTaxRegimen)
class IncomeTaxRegimenAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [IncomeTaxRegimenResource]
    inlines = [IncomeTaxInline]
    list_display = ("id","code_regimen","description","is_active")

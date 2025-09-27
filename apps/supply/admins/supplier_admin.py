from django.contrib import admin
from apps.supply.models.supplier_model import Supplier
from apps.supply.resources.supplier_resource import SupplierResource
from import_export.admin import ImportExportModelAdmin
from unfold.admin import (ModelAdmin, StackedInline)
from apps.supply.models.supplier_regimen_model import SupplierRegimen
from apps.supply.models.supplier_address_model import SupplierAddress



class SupplierRegimenInline(StackedInline):
    model = SupplierRegimen
    extra = 0
    fields = ("income_tax_regimen",)

class SupplierAddressInline(StackedInline):
    model = SupplierAddress
    extra = 0

@admin.register(Supplier)
class SupplierAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [SupplierResource]
    list_display = ("name", "tax_payer","is_active")
    inlines = [SupplierAddressInline,SupplierRegimenInline]
 

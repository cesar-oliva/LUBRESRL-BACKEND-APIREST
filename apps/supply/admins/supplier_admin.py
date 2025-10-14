from django.contrib import admin
from apps.supply.models.supplier_model import Supplier
from apps.supply.resources.supplier_resource import SupplierResource
from import_export.admin import ImportExportModelAdmin
from unfold.admin import (ModelAdmin, StackedInline)
from apps.supply.models.supplier_regimen_model import SupplierRegimen
from apps.supply.models.supplier_address_model import SupplierAddress
from apps.supply.models.supplier_withholding_model import SupplierWithholding
from apps.supply.services.supplier_service import SupplierService



class SupplierRegimenInline(StackedInline):
    model = SupplierRegimen
    extra = 0
    fields = ("income_tax_regimen",)

class SupplierAddressInline(StackedInline):
    model = SupplierAddress
    extra = 0
    
class SupplierWithholdingInline(StackedInline):
    model = SupplierWithholding
    extra = 0

@admin.register(Supplier)
class SupplierAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [SupplierResource]
    list_display = ("name", "tax_payer","is_active")
    inlines = [SupplierAddressInline, SupplierRegimenInline, SupplierWithholdingInline]
    
    def save_model(self, request, obj, form, change):
        if not change:
            service = SupplierService()
            supplier_data = form.cleaned_data
            # Aquí deberías adaptar los datos esperados por el service
            service.create_supplier(
                supplier_data=supplier_data,
                addresses_data=[],  # completar si querés manejar esto también
                regimens_data=[]
            )
        else:
            super().save_model(request, obj, form, change)
 

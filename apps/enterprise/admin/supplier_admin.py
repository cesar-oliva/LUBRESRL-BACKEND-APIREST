from django.contrib import admin
from apps.enterprise.models.supplier_model import Supplier
from apps.enterprise.resources.supplier_resource import SupplierResource
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin

@admin.register(Supplier)
class SupplierAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [SupplierResource]
    list_display = ('name','is_active') 
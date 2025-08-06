from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from apps.common.models.address_model import Address
from apps.common.resources.address_resource import AddressResource


@admin.register(Address)
class AddressAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [AddressResource]
    list_display = ("street", "number", "is_active")

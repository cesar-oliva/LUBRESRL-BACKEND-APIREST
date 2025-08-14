from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from apps.rrhh.resources.type_of_contract_resource import (
    TypeOfContractResource,
)
from apps.rrhh.models.type_of_contract_model import TypeOfContract


@admin.register(TypeOfContract)
class TypeOfContractAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [TypeOfContractResource]
    list_display = ("code", "description", "is_active")

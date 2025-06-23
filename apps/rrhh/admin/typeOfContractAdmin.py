from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from apps.rrhh.resources.typeOfContract import TypeOfContractResource

class TypeOfContractAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [TypeOfContractResource]
    list_display = ('code','description','is_active') 
from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from apps.common.models.zipcode_model import ZipCode
from apps.common.resources.zipcode_resource import ZipCodeResource


@admin.register(ZipCode)
class ZipCodeAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [ZipCodeResource]
    list_display = ("code",)
    ordering = ("code",)
    search_fields = ("code",)

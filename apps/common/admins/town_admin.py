from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from apps.common.models.town_model import Town
from apps.common.resources.town_resource import TownResource


@admin.register(Town)
class TownAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [TownResource]
    list_display = ("id","code", "name" )
    ordering = ("name",)
    search_fields = ("name", "code")

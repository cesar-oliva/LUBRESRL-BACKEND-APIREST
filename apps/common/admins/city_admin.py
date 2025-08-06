from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from apps.common.models.city_model import City
from apps.common.resources.city_resource import CityResource


@admin.register(City)
class CityAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [CityResource]
    list_display = ("id", "description", "state_id")
    ordering = ("description",)
    search_fields = ("description",)

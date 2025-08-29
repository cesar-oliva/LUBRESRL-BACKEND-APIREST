from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from apps.common.models.country_model import Country
from apps.common.resources.country_resource import CountryResource


@admin.register(Country)
class CountryAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [CountryResource]
    list_display = ("id", "name", "iso_alpha_2", "iso_alpha_3", "iso_numeric")
    ordering = ("name",)
    search_fields = ("name",)

from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from apps.common.models.state_model import State
from apps.common.resources.state_resource import StateResource


@admin.register(State)
class StateAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [StateResource]
    list_display = ("id", "name", "iso_numeric", "iso_alpha_2")
    ordering = ("name",)
    search_fields = ("name", "iso_numeric", "iso_alpha_2")

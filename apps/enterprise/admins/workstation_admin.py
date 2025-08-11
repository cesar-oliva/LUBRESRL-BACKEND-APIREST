from django.contrib import admin
from apps.enterprise.models.workstation_model import Workstation
from apps.enterprise.resources.workstation_resource import WorkstationResource
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin


@admin.register(Workstation)
class WorkstationAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [WorkstationResource]
    list_display = ("description", "is_active")

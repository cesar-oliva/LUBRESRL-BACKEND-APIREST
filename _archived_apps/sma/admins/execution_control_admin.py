from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from apps.sma.models.execution_control_model import ExecutionControl
from apps.sma.resources.execution_control_resource import (
    ExecutionControlResource,
)


@admin.register(ExecutionControl)
class ExecutionControlAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [ExecutionControlResource]

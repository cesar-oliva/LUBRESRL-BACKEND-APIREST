from django.contrib import admin
from apps.training.models.trainer_model import Trainer
from apps.training.resources.trainer_resource import TrainerResource
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin


@admin.register(Trainer)
class TrainerAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [TrainerResource]
    list_display = (
        "last_name",
        "first_name",
        "profession",
        "enrollment",
        "expiration",
        "is_active",
    )

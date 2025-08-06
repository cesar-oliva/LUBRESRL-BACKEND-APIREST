from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from apps.common.models.gender_model import Gender
from apps.common.resources.gender_resource import GenderResource


@admin.register(Gender)
class GenderAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [GenderResource]
    list_display = ("description", "is_active")

from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin

from apps.quality.models import FindingType


@admin.register(FindingType)
class FindingTypeAdmin(ImportExportModelAdmin, ModelAdmin):
    list_display = ("code", "name", "description", "is_active")
    list_filter = ("code", "is_active")
    search_fields = ("code", "name", "description")
    list_per_page = 20
    ordering = ("code",)


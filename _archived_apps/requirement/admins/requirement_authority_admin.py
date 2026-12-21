from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from apps.requirement.models.requirement_authority_model import (
    RequirementAuthority,
)
from apps.requirement.resources.requirement_authority_resource import (
    RequirementAuthorityResource,
)


@admin.register(RequirementAuthority)
class RequirementAuthorityAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [RequirementAuthorityResource]
    list_display = ("id", "acronym", "name", "jurisdiction")
    search_fields = (
        "name",
        "acronym",
    )

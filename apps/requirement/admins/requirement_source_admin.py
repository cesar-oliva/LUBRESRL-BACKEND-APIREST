from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from apps.common.utils.pdf_link_util import pdf_link
from apps.requirement.models.requirement_source_model import RequirementSource
from apps.requirement.resources.requirement_source_resource import (
    RequirementSourceResource,
)


@admin.register(RequirementSource)
class RequirementSourceAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [RequirementSourceResource]
    list_display = (
        "id",
        "requirement_authority",
        "name",
        "description",
        "pdf_link_display",
    )
    search_fields = ("name",)

    class Media:
        css = {"all": ("fontawesome/css/all.min.css",)}

    def pdf_link_display(self, obj):
        return pdf_link(obj.pdf_file)

    pdf_link_display.short_description = "PDF"

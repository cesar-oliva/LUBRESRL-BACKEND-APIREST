from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from django.utils.html import format_html
from apps.sma.models.requirement_source_model import RequirementSource

@admin.register(RequirementSource)
class RequirementSourceAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [RequirementSource]
    list_display = ("id", "name", "description","pdf_link")
    search_fields = ("name",)

    class Media:
        css = {
            'all': ('fontawesome/css/all.min.css',)
        }

    def pdf_link(self, obj):
        if obj.pdf_file:
            return format_html(
            '<a href="{}" target="_blank" title="Ver PDF">'
            '<i class="fa-solid fa-file-pdf" style="color:red; font-size:18px;"></i>'
            '</a>',
            obj.pdf_file.url
        )
        return "—"
    
    pdf_link.short_description = "PDF"
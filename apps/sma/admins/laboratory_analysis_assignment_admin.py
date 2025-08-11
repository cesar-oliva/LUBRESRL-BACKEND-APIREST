from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin, StackedInline, TabularInline
from apps.sma.models.laboratory_analysis_assignment_model import (
    LaboratoryAnalysisAssignment,
)
from apps.sma.enums.analysis_choice_enum import AnalysisChoice

from apps.sma.resources.laboratory_analysis_assignment_resource import (
    LaboratoryAnalysisAssignmentResource,
)
from django.utils.html import format_html
from apps.common.utils.pdf_link import pdf_link
from django.forms import Textarea


@admin.register(LaboratoryAnalysisAssignment)
class LaboratoryAnalysisAssignmentAdmin(ImportExportModelAdmin, ModelAdmin):
    list_display = (
        "sampling_point",
        "usage",
        "water_supply_system",
        "validity_in_days",
        "expiration_date",
        "latest_pdf",
        "status_colored",
    )

    resource_class = LaboratoryAnalysisAssignmentResource

    class Media:
        css = {"all": ("fontawesome/css/all.min.css",)}

    @admin.display(description="status")
    def status_colored(self, obj):
        color = {
            AnalysisChoice.VALID: "green",
            AnalysisChoice.TO_UPDATE: "orange",
            AnalysisChoice.EXPIRED: "red",
            AnalysisChoice.OUT_OF_SERVICE: "gray",
        }.get(obj.status, "black")

        # Obtenemos la etiqueta de la elección de status (equivalente a
        # get_status_display)
        label = dict(AnalysisChoice.choices).get(obj.status, obj.status)

        return format_html(
            '<span style="color: {};"><strong>{}</strong></span>', color, label
        )

    @admin.display(description="Expiration Date")
    def expiration_date(self, obj):
        inspection = obj.inspections.order_by("-expiration_date").first()
        if inspection and inspection.expiration_date:
            return inspection.expiration_date
        return "N/A"

    @admin.display(description="Evidencia")
    def latest_pdf(self, obj):
        last_inspection = obj.inspections.order_by("-expiration_date").first()
        if last_inspection and last_inspection.pdf_file:
            print(last_inspection.pdf_file)
            return pdf_link(last_inspection.pdf_file)
        return "-"

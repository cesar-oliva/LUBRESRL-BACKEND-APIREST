from django.contrib import admin
from django.utils.html import format_html
from apps.common.utils.pdf_link_util import pdf_link
from django.forms import Textarea
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin, StackedInline, TabularInline
from apps.requirement.models.evidence_analysis_laboratory_model import (
    LaboratoryAnalysisEvidence,
)
from apps.requirement.enums.analysis_choice_enum import AnalysisChoice

from apps.requirement.resources.evidence_laboratory_analysis_resource import (
    LaboratoryAnalysisEvidenceResource,
)


@admin.register(LaboratoryAnalysisEvidence)
class LaboratoryAnalysisEvidenceAdmin(ImportExportModelAdmin, ModelAdmin):
    list_display = (
        "sampling_point",
        "usage",
        "water_supply_system",
        "validity_in_days",
        "expiration_date",
        "latest_pdf",
        "status_colored",
    )

    resource_class = LaboratoryAnalysisEvidenceResource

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
        if obj.laboratory_analysis:
            inspection = obj.laboratory_analysis.laboratory_evidence.order_by(
                "-expiration_date"
            ).first()
            if inspection and inspection.expiration_date:
                return inspection.expiration_date
        return "N/A"

    @admin.display(description="Evidencia")
    def latest_pdf(self, obj):
        if obj.laboratory_analysis:
            last_inspection = (
                obj.laboratory_analysis.laboratory_evidence.order_by(
                    "-expiration_date"
                ).first()
            )
            if last_inspection and last_inspection.pdf_file:
                return pdf_link(last_inspection.pdf_file)
        return "-"

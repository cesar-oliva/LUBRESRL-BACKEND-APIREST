from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin, StackedInline, TabularInline
from apps.sma.models.fire_extinguisher_model import FireExtinguisher
from apps.sma.enums.extinguisher_choice_enum import FireExtinguisherChoice
from apps.sma.resources.fire_extinguisher_resource import (
    FireExtinguisherResource,
)
from apps.requirement.models.evidence_fire_extinguisher_model import (
    FireExtinguisherEvidence,
)
from django.utils.html import format_html
from django.forms import Textarea


# Inline para evaluations
class FireExtinguisherEvidenceInline(StackedInline):
    model = FireExtinguisherEvidence
    extra = 0
    show_change_link = True
    list_display = [
        "extinguisher",
        "supply",
        "issue_date",
    ]
    fields = [
        "extinguisher",
        "supply",
        "issue_date",
        "validity_in_days",
        "expiration_date",
        "iso_code",
        "approval",
        "notes",
        "pdf_file",
    ]
    readonly_fields = ("creation_date", "updated_date")


@admin.register(FireExtinguisher)
class FireExtinguisherAdmin(ImportExportModelAdmin, ModelAdmin):
    list_display = [
        "serial_number",
        "brand",
        "kind",
        "weight_kg",
        "business_unit",
        "department",
        "requirement_regulatory",
        "location",
        "hydraulic_test_year",
        "expiration_date",
        "status_colored",
    ]
    fields = [
        "serial_number",
        "brand",
        "kind",
        "weight_kg",
        "location",
        "hydraulic_test_year",
        "business_unit",
        "department",
        "requirement_regulatory",
    ]
    list_filter = ("serial_number",)
    search_fields = ("serial_number",)
    resource_class = FireExtinguisherResource
    inlines = [FireExtinguisherEvidenceInline]

    @admin.display(description="status")
    def status_colored(self, obj):
        color = {
            FireExtinguisherChoice.VALID: "green",
            FireExtinguisherChoice.TO_UPDATE: "orange",
            FireExtinguisherChoice.EXPIRED: "red",
            FireExtinguisherChoice.OUT_OF_SERVICE: "gray",
        }.get(obj.status, "black")

        # Obtenemos la etiqueta de la elección de status (equivalente a
        # get_status_display)
        label = dict(FireExtinguisherChoice.choices).get(
            obj.status, obj.status
        )

        return format_html(
            '<span style="color: {};"><strong>{}</strong></span>', color, label
        )

    @admin.display(description="Expiration Date")
    def expiration_date(self, obj):
        inspection = obj.fireextinguisher_evidence.order_by(
            "-expiration_date"
        ).first()
        if inspection and inspection.expiration_date:
            return inspection.expiration_date
        return "N/A"

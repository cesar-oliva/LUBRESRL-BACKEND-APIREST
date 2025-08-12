from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin, StackedInline, TabularInline
from apps.requirement.models.evidence_fire_extinguisher_model import (
    FireExtinguisherEvidence,
)
from django.utils.html import format_html


@admin.register(FireExtinguisherEvidence)
class FireExtinguisherEvidenceAdmin(ImportExportModelAdmin, ModelAdmin):
    list_display = (
        "supply",
        "iso_code",
        "notes",
        "expiration_date",
    )

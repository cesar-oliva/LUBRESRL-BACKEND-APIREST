from django.contrib import admin, messages
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin, StackedInline

from apps.quality.models import (
    ContainmentAction,
    CorrectiveAction,
    NonConformity,
)
from apps.quality.services.non_conformity_service import close_finding


class CorrectiveActionInline(StackedInline):
    model = CorrectiveAction
    extra = 0
    fields = (
        "action_type",
        "description",
        "responsible",
        "resources",
        "original_due_date",
        "due_date",
        "status",
        "implemented_at",
    )
    readonly_fields = ("original_due_date", "implemented_at")


class ContainmentActionInline(StackedInline):
    model = ContainmentAction
    extra = 0
    fields = ("description", "taken_at", "responsible", "completed")
    readonly_fields = ("taken_at",)


@admin.register(NonConformity)
class NonConformityAdmin(ImportExportModelAdmin, ModelAdmin):
    inlines = [ContainmentActionInline, CorrectiveActionInline]
    actions = ("close_selected_findings",)
    list_display = (
        "reference",
        "title",
        "process_area",
        "finding_types_display",
        "priority",
        "status",
        "age_display",
        "risk_significant",
        "assigned_to",
        "is_active",
    )
    list_filter = (
        "status",
        "priority",
        "risk_significant",
        "finding_types",
        "process_area",
        "is_active",
    )
    search_fields = (
        "reference",
        "title",
        "description",
        "process_area__description",
        "assigned_to__first_name",
        "assigned_to__last_name",
    )
    readonly_fields = (
        "reference",
        "creation_date",
        "updated_date",
        "validated_by",
        "validated_at",
        "closure_requested_at",
        "closed_at",
        "closed_by",
    )
    list_select_related = ("process_area", "assigned_to")
    list_per_page = 20
    date_hierarchy = "detected_date"
    ordering = ("status", "-detected_date", "-id")

    @admin.display(description="Tipos de hallazgo")
    def finding_types_display(self, obj):
        return ", ".join(obj.finding_types.values_list("name", flat=True))

    @admin.display(description="Antigüedad")
    def age_display(self, obj):
        alert = obj.age_alert
        if alert == "priority_review":
            return f"{obj.age_days} días - REVISIÓN PRIORITARIA"
        if alert == "over_30_days":
            return f"{obj.age_days} días - ALERTA"
        return f"{obj.age_days} días"

    @admin.action(description="Autorizar cierre de hallazgos seleccionados")
    def close_selected_findings(self, request, queryset):
        closed = 0
        errors = []
        for finding in queryset:
            try:
                close_finding(finding, request.user)
                closed += 1
            except Exception as exc:
                errors.append(f"{finding.reference}: {exc}")
        if closed:
            self.message_user(
                request,
                f"{closed} hallazgo(s) cerrado(s) correctamente.",
                messages.SUCCESS,
            )
        if errors:
            self.message_user(
                request,
                "No se pudieron cerrar: " + "; ".join(errors),
                messages.ERROR,
            )

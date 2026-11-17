from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin

from apps.quality.models import (
    ContainmentAction,
    CorrectiveAction,
    EffectivenessVerification,
)


@admin.register(ContainmentAction)
class ContainmentActionAdmin(ImportExportModelAdmin, ModelAdmin):
    list_display = (
        "non_conformity",
        "description",
        "taken_at",
        "responsible",
        "completed",
    )
    list_filter = ("completed", "taken_at")
    search_fields = (
        "non_conformity__reference",
        "non_conformity__title",
        "description",
        "responsible__first_name",
        "responsible__last_name",
    )
    readonly_fields = ("taken_at", "creation_date", "updated_date")
    list_select_related = ("non_conformity", "responsible")
    list_per_page = 20
    date_hierarchy = "taken_at"


@admin.register(CorrectiveAction)
class CorrectiveActionAdmin(ImportExportModelAdmin, ModelAdmin):
    list_display = (
        "non_conformity",
        "action_type",
        "responsible",
        "due_date",
        "original_due_date",
        "status",
        "overdue_display",
        "implemented_at",
    )
    list_filter = ("action_type", "status", "responsible")
    search_fields = (
        "non_conformity__reference",
        "non_conformity__title",
        "description",
        "responsible__first_name",
        "responsible__last_name",
    )
    readonly_fields = (
        "original_due_date",
        "implemented_at",
        "creation_date",
        "updated_date",
    )
    list_select_related = ("non_conformity", "responsible")
    list_per_page = 20
    date_hierarchy = "due_date"
    ordering = ("status", "due_date")

    @admin.display(boolean=True, description="Vencida")
    def overdue_display(self, obj):
        return obj.is_overdue


@admin.register(EffectivenessVerification)
class EffectivenessVerificationAdmin(ImportExportModelAdmin, ModelAdmin):
    list_display = (
        "action",
        "result",
        "observation_period_days",
        "evaluated_at",
        "verified_by",
    )
    list_filter = ("result", "evaluated_at")
    search_fields = (
        "action__non_conformity__reference",
        "action__description",
        "notes",
        "verified_by__username",
    )
    readonly_fields = ("evaluated_at", "creation_date", "updated_date")
    list_select_related = ("action", "verified_by")
    list_per_page = 20
    date_hierarchy = "evaluated_at"

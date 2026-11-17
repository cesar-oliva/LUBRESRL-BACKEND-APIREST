from django.contrib import admin
from unfold.admin import ModelAdmin

from apps.quality.models import DueDateChange, NonConformityHistory


@admin.register(NonConformityHistory)
class NonConformityHistoryAdmin(ModelAdmin):
    list_display = (
        "non_conformity",
        "action",
        "field_name",
        "changed_at",
        "changed_by",
    )
    list_filter = ("action", "changed_at")
    search_fields = (
        "non_conformity__reference",
        "non_conformity__title",
        "action",
        "field_name",
        "justification",
    )
    readonly_fields = (
        "non_conformity",
        "action",
        "field_name",
        "old_value",
        "new_value",
        "justification",
        "changed_at",
        "changed_by",
    )
    list_select_related = ("non_conformity", "changed_by")
    list_per_page = 30
    date_hierarchy = "changed_at"


@admin.register(DueDateChange)
class DueDateChangeAdmin(ModelAdmin):
    list_display = (
        "action",
        "previous_due_date",
        "new_due_date",
        "justification",
        "changed_by",
        "changed_at",
    )
    list_filter = ("changed_at",)
    search_fields = (
        "action__non_conformity__reference",
        "action__description",
        "justification",
        "changed_by__username",
    )
    readonly_fields = (
        "action",
        "previous_due_date",
        "new_due_date",
        "justification",
        "changed_by",
        "changed_at",
        "creation_date",
        "updated_date",
    )
    list_select_related = ("action", "changed_by")
    list_per_page = 30
    date_hierarchy = "changed_at"

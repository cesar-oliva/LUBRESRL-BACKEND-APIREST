from import_export.admin import ImportExportModelAdmin
from django.contrib import admin
from django.contrib import messages
from unfold.admin import ModelAdmin, StackedInline
from apps.rrhh.resources.vacation_summary_resource import (
    VacationSummaryResource,
)
from apps.rrhh.models.vacation_trip_model import VacationTrip
from apps.rrhh.services.vacationSummaryService import VacationSummaryService
from apps.rrhh.services.vacationTripService import VacationTripService
from apps.rrhh.models.vacation_summary_model import VacationSummary


class VacationTripInline(StackedInline):
    model = VacationTrip
    extra = 0
    fields = (
        "employee_display",
        "start_date",
        "end_date",
        "requested_days_display",
        "state",
    )
    readonly_fields = (
        "employee_display",
        "requested_days_display",
    )

    def requested_days_display(self, obj):
        if obj.start_date and obj.end_date:
            return (obj.end_date - obj.start_date).days + 1
        return "-"

    requested_days_display.short_description = "Días Solicitados"

    def employee_display(self, obj):
        return VacationTripService.get_employee_full_name(obj)

    employee_display.short_description = "Empleado"


@admin.register(VacationSummary)
class VacationSummaryAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [VacationSummaryResource]
    actions = ["calcular_vacaciones"]
    inlines = [VacationTripInline]
    list_display = (
        "contract",
        "full_name",
        "period",
        "total_vacation_days",
        "total_aproved_days",
        "in_requests_days",
        "remaining_days",
    )
    list_filter = ("period",)
    list_per_page = 10
    search_fields = (
        "period",
        "contract__id",
        "contract__employee__first_name",
        "contract__employee__last_name",
    )
    ordering = ("contract__id",)

    def full_name(self, obj):
        return VacationSummaryService.get_employee_full_name(obj)

    full_name.short_description = "Nombre completo"

    def total_aproved_days(self, obj):
        return VacationSummaryService.calculate_total_taken_html(obj)

    total_aproved_days.short_description = "Días Tomados"

    def in_requests_days(self, obj):
        return VacationSummaryService.calculate_total_requested_days_html(obj)

    in_requests_days.short_description = "Días Solicitados"

    def remaining_days(self, obj):
        return VacationSummaryService.calculate_remaining_days_html(obj)

    remaining_days.short_description = "Días Pendientes"

    @admin.action(description="Calcular días de vacaciones del período actual")
    def calcular_vacaciones(self, request, queryset):
        try:
            print("entrando")
            VacationSummaryService.update_vacation_summaries_period()
            print("saliendo")
            self.message_user(
                request,
                "Vacaciones actualizadas correctamente.",
                messages.SUCCESS,
            )
        except Exception as e:
            self.message_user(
                request, f"Error al actualizar: {e}", messages.ERROR
            )

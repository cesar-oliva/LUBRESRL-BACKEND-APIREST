from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from apps.rrhh.resources.vacation_trip_resource import VacationTripResource
from apps.rrhh.resources.vacation_trip_resource import VacationTrip


@admin.register(VacationTrip)
class VacationTripAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [VacationTripResource]
    list_display = (
        "contract",
        "full_name",
        "period",
        "start_date",
        "end_date",
        "state",
    )

    def full_name(self, obj):
        return obj.vacation_summary.contract.employee

    full_name.short_description = "Nombre completo"

    def period(self, obj):
        return obj.vacation_summary.period

    period.short_description = "Periodo"

    def contract(self, obj):
        return obj.vacation_summary.contract

    contract.short_description = "Contrato"

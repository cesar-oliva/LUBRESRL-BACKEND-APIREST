from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from apps.rrhh.resources.vacation_trip_resource import VacationTripResource
from apps.rrhh.resources.vacation_trip_resource import VacationTrip


@admin.register(VacationTrip)
class VacationTripAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [VacationTripResource]
    list_display = ("start_date", "end_date", "state")

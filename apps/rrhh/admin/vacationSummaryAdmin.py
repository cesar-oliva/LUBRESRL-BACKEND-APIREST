from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from rrhh.resources.vacationSummary import VacationSummaryResource


class VacationSummaryAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [VacationSummaryResource]
    list_display = ('employee','period','total_vacation_days','total_requested_days','remaining_days')
    list_filter = ('period',)
    search_fields = ('employee__first_name', 'employee__last_name', 'employee__dni')
    ordering = ('period', 'employee__last_name', 'employee__first_name')
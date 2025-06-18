from django.contrib import admin
from django.db import models
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin, StackedInline
from rrhh.resources.vacationSummary import VacationSummaryResource
from rrhh.models.vacationTrip import VacationTrip


class VacationTripInline(StackedInline):
    model = VacationTrip
    extra = 0
    fields = ('start_date', 'end_date', 'state', 'requested_days_display', 'work_days_display', 'vacation_days_display')
    readonly_fields = ('requested_days_display', 'work_days_display', 'vacation_days_display')

    def requested_days_display(self, obj):
        return obj.requested_days
    requested_days_display.short_description = 'Días Solicitados'

    def work_days_display(self, obj):
        return obj.work_days
    work_days_display.short_description = 'Días Laborables'

    def vacation_days_display(self, obj):
        return obj.vacation_days
    vacation_days_display.short_description = 'Días de Vacación'
    

class VacationSummaryAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [VacationSummaryResource]
    inlines = [VacationTripInline]
    list_display = ('contract','full_name','period','total_vacation_days','total_requested_days', 'remaining_days')
    list_filter = ('period','contract')
    search_fields = ('period', 'contract',)
    ordering = ('contract__id',)
    
    def total_vacation_days(self, obj):
        return obj.get_vacation_days
    total_vacation_days.short_description = 'Dias Vacaciones'

    def full_name(self, obj):
        return obj.contract.employee.get_full_name()
    full_name.short_description = 'Nombre completo'
    
    def total_requested_days(self, obj):
        return obj.total_requested_days
    total_requested_days.short_description = 'Días Solicitados'

    def remaining_days(self, obj):
        return obj.remaining_days
    remaining_days.short_description = 'Días Pendientes'
            
    
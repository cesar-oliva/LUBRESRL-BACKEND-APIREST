from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from rrhh.resources.vacationTrip import VacationTripResource


class VacationTripAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [VacationTripResource]
    list_filter = ('period','state',) # agregar filtro
    search_fields = ('period','contract__employee__first_name', 'contract__employee__last_name') #campos para realizar busqueda
    readonly_fields = ('number_of_days_requested',)
    list_display = ('period','full_name','vacation_days','number_of_days_requested','vacation_days_remaining','is_active') 
    
    def full_name(self, obj):
        return obj.contract.employee.get_full_name()
    full_name.short_description = "Nombre completo"
    
    def vacation_days(self, obj):
        return obj.get_vacation_days
    vacation_days.short_description = 'Dias Vacaciones'
    
    def vacation_days_remaining(self, obj):
        return obj.vacation_days_remaining
    vacation_days_remaining.short_description = 'Días pendientes'
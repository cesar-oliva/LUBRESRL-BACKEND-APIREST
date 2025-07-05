from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin, StackedInline
from apps.rrhh.resources.vacation_summary_resource import VacationSummaryResource
from apps.rrhh.models.vacation_trip_model import VacationTrip
from apps.rrhh.services.vacationSummaryService import VacationSummaryService
from apps.rrhh.services.vacationTripService import VacationTripService

class VacationTripInline(StackedInline):
    model = VacationTrip
    extra = 0
    fields = ('employee_display','start_date', 'end_date', 'requested_days_display', 'state')
    readonly_fields = ('employee_display','requested_days_display',)  
    
    
    def requested_days_display(self, obj):
        if obj.start_date and obj.end_date:
            return (obj.end_date - obj.start_date).days + 1
        return "-"
    requested_days_display.short_description = 'Días Solicitados'
    
    def employee_display(self, obj):
        return VacationTripService.get_employee_full_name(obj)
    employee_display.short_description = 'Empleado'
    
class VacationSummaryAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [VacationSummaryResource]
    inlines = [VacationTripInline]
    list_display = ('contract','full_name','period','total_vacation_days','total_requested_days','in_progress_days', 'remaining_days')
    list_filter = ('period',)
    list_per_page = 10 
    search_fields = ('period','contract__id', 'contract__employee__first_name','contract__employee__last_name',)
    ordering = ('contract__id',)
    
    def full_name(self, obj):
        return VacationSummaryService.get_employee_full_name(obj)
    full_name.short_description = 'Nombre completo'

    def total_vacation_days(self, obj):
        return VacationSummaryService.get_total_vacation_days(obj)
    total_vacation_days.short_description = 'Días Vacaciones'

    
    def total_requested_days(self, obj):
        return VacationSummaryService.calculate_total_requested_days_aproved_html(obj)
    total_requested_days.short_description = 'Días Tomados'

    def remaining_days(self, obj):
        return VacationSummaryService.calculate_remaining_days_html(obj)
    remaining_days.short_description = 'Días Pendientes'
    
    def in_progress_days(self, obj):
        return VacationSummaryService.calculate_total_requested_days_pendding_html(obj)
    in_progress_days.short_description = 'Días en curso'
            
    
from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from apps.sma.models.fire_extinguisher_model import FireExtinguisher, FireExtinguisherStatus
from apps.sma.models.fire_extinguisher_inspection_model import FireExtinguisherInspection
from django.utils.html import format_html



# Inline para evaluations
class FireExtinguisherInspectionInline(admin.TabularInline):
    model = FireExtinguisherInspection
    extra = 0
    fields = ('extinguisher', 'inspection_date','notes', 'result')
    readonly_fields = ('creation_date', 'updated_date')
    show_change_link = True

@admin.register(FireExtinguisher)
class FireExtinguisherAdmin(ImportExportModelAdmin, ModelAdmin):
    list_display = ('serial_number','brand','kind','weight_kg','department_business_unit','location','status_colored')
    list_filter = ('kind', 'serial_number', 'weight_kg')
    search_fields = ('serial_number',)
    inlines = [FireExtinguisherInspectionInline]
    
    @admin.display(description='status')
    def status_colored(self, obj):
        color = {
            FireExtinguisherStatus.VALID: 'green',
            FireExtinguisherStatus.TO_UPDATE: 'orange',
            FireExtinguisherStatus.EXPIRED: 'red',
        }.get(obj.status, 'black')  

        label = obj.get_status_display()
        return format_html('<span style="color: {};"><strong>{}</strong></span>', color, label)


  
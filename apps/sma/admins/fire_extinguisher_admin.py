from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin, StackedInline, TabularInline
from apps.sma.models.fire_extinguisher_model import FireExtinguisher, FireExtinguisherStatus
from apps.sma.models.fire_extinguisher_inspection_report_model import FireExtinguisherInspectionReport
from apps.sma.resources.fire_extinguisher_resource import  FireExtinguisherResource
from django.utils.html import format_html
from django.forms import Textarea



# Inline para evaluations
class FireExtinguisherInspectionReportInline(StackedInline):
    model = FireExtinguisherInspectionReport
    extra = 0
    show_change_link = True  
    fields = ('extinguisher','supply', 'result', 'expiration_date','notes')
    readonly_fields = ('creation_date', 'updated_date')
    
    # def formfield_for_dbfield(self, db_field, **kwargs):
    #     formfield = super().formfield_for_dbfield(db_field, **kwargs)
    #     if db_field.name == 'notes':
    #         formfield.widget = Textarea(attrs={'rows': 2, 'cols': 40,'style': 'color: black;'})
    #     return formfield

@admin.register(FireExtinguisher)
class FireExtinguisherAdmin(ImportExportModelAdmin, ModelAdmin):
    list_display = ('serial_number','brand','kind','weight_kg','department_business_unit','location','hydraulic_test_year','expiration_date','status_colored')
    list_filter = ('department_business_unit',)
    search_fields = ('serial_number','department_business_unit')
    resource_class = FireExtinguisherResource
    inlines = [FireExtinguisherInspectionReportInline]

    @admin.display(description='status')
    def status_colored(self, obj):
        color = {
            FireExtinguisherStatus.VALID: 'green',
            FireExtinguisherStatus.TO_UPDATE: 'orange',
            FireExtinguisherStatus.EXPIRED: 'red',
            FireExtinguisherStatus.OUT_OF_SERVICE: 'gray'
        }.get(obj.status, 'black')

        # Obtenemos la etiqueta de la elección de status (equivalente a get_status_display)
        label = dict(FireExtinguisherStatus.choices).get(obj.status, obj.status)

        return format_html('<span style="color: {};"><strong>{}</strong></span>', color, label)
    
    @admin.display(description='Expiration Date')
    def expiration_date(self, obj):
        inspection = obj.inspections.order_by('-expiration_date').first()
        if inspection and inspection.expiration_date:
            return inspection.expiration_date
        return "N/A"
    
  
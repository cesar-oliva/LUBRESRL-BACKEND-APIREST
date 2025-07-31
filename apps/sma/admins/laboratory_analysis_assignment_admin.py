from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin, StackedInline, TabularInline
from apps.sma.models.laboratory_analysis_assignment_model import LaboratoryAnalysisAssignment, LaboratoryAnalysisStatus
from apps.sma.models.laboratory_analysis_inspection_report_model import LaboratoryAnalysisInspectionReport
from apps.sma.resources.laboratory_analysis_assignment_resource import  LaboratoryAnalysisAssignmentResource
from django.utils.html import format_html
from apps.common.utils.pdf_link import pdf_link
from django.forms import Textarea


# Inline para evaluations
class LaboratoryAnalysisInspectionReportInline(StackedInline):
    model = LaboratoryAnalysisInspectionReport
    extra = 0
    show_change_link = True
    fields = ('supply', 'result', 'expiration_date', 'notes','pdf_file')
    readonly_fields = ('creation_date', 'updated_date')
        
    # def formfield_for_dbfield(self, db_field, **kwargs):
    #     formfield = super().formfield_for_dbfield(db_field, **kwargs)
    #     if db_field.name == 'notes':
    #         formfield.widget = Textarea(attrs={'rows': 2, 'cols': 40,'style': 'color: black;'})
    #     return formfield

@admin.register(LaboratoryAnalysisAssignment)
class LaboratoryAnalysisAssignmentAdmin(ImportExportModelAdmin, ModelAdmin):
    list_display = ('laboratory_analysis','sampling_point','usage','water_supply_system','validity_in_days','expiration_date','latest_pdf','status_colored')
    list_filter = ('department_business_unit',)
    search_fields = ('department_business_unit',)
    resource_class = LaboratoryAnalysisAssignmentResource
    inlines = [LaboratoryAnalysisInspectionReportInline]
    
    class Media:
        css = {
            'all': ('fontawesome/css/all.min.css',)
        }
    

    @admin.display(description='status')
    def status_colored(self, obj):
        color = {
            LaboratoryAnalysisStatus.VALID: 'green',
            LaboratoryAnalysisStatus.TO_UPDATE: 'orange',
            LaboratoryAnalysisStatus.EXPIRED: 'red',
            LaboratoryAnalysisStatus.OUT_OF_SERVICE: 'gray'
        }.get(obj.status, 'black')

        # Obtenemos la etiqueta de la elección de status (equivalente a get_status_display)
        label = dict(LaboratoryAnalysisStatus.choices).get(obj.status, obj.status)

        return format_html('<span style="color: {};"><strong>{}</strong></span>', color, label)
    
    @admin.display(description='Expiration Date')
    def expiration_date(self, obj):
        inspection = obj.inspections.order_by('-expiration_date').first()
        if inspection and inspection.expiration_date:
            return inspection.expiration_date
        return "N/A"
    
    @admin.display(description='Evidencia')
    def latest_pdf(self, obj):
        last_inspection = obj.inspections.order_by('-expiration_date').first()
        if last_inspection and last_inspection.pdf_file:
            print(last_inspection.pdf_file)
            return pdf_link(last_inspection.pdf_file)
        return "-"
    
    
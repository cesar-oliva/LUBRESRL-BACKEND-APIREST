from django.contrib import admin
from apps.enterprise.models.workstation_model import Workstation
from apps.enterprise.models.workstation_rotation_model import WorkstationRotation
from apps.enterprise.models.department_model import Department
from apps.enterprise.models.vehicle_model import Vehicle
from apps.enterprise.models.business_unit_model import BusinessUnit
from apps.enterprise.models.enterprise_model import Enterprise
from apps.enterprise.resources.business_unit_resource import BusinessUnitResource
from apps.enterprise.resources.department_resource import DepartmentResource
from apps.enterprise.resources.workstation_resource import WorkstationResource
from apps.enterprise.resources.workstation_rotation_resource import WorkstationRotationResource
from apps.enterprise.resources.enterprise_resource import EnterpriseResource
from apps.enterprise.resources.vehicle_resource import VehicleResource
from import_export.admin import ImportExportModelAdmin
#from unfold.contrib.import_export.forms import ExportForm, ImportForm, SelectableFieldsExportForm
from unfold.admin import ModelAdmin
from unfold.contrib.filters.admin import RangeDateFilter
from apps.enterprise.models.department_business_unit_model import DepartmentBusinessUnit
from apps.common.utils.pdf_link import pdf_link


class BusinessUnitAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [BusinessUnitResource]
    list_display = ('description','is_active','creation_date') 
    #import_form_class = ImportForm
    #export_form_class = ExportForm
    #export_form_class = SelectableFieldsExportForm
    list_filter = [
        'description',
        ('creation_date',RangeDateFilter) 
                   ]
    list_filter_submit = True

class WorkstationAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [WorkstationResource]
    list_display = ('description','is_active') 


class WorkstationRotationAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [WorkstationRotationResource]


class EnterpriseAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [EnterpriseResource]
    list_display = ('cuit','name','street','number','town','is_active') 

class DepartmentAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [DepartmentResource]
    list_display = ('id','description','is_active') 


@admin.register(DepartmentBusinessUnit)
class DepartmentBusinessUnitAdmin(ImportExportModelAdmin, ModelAdmin):
    list_display = ('id','business_unit','department')
    search_fields = ('business_unit__description','department__description')
    list_filter = ('business_unit','department')
    
@admin.register(Vehicle)
class VehicleAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [VehicleResource]
    list_display = ('license_plate','brand','model','year','chassis_number','pdf_link_display')
    search_fields = ('license_plate','brand')
    
    class Media:
        css = {
            'all': ('fontawesome/css/all.min.css',)
        }

    def pdf_link_display(self, obj):
        return pdf_link(obj.pdf_file)

    pdf_link_display.short_description = "titulo"

admin.site.register(Workstation, WorkstationAdmin)
admin.site.register(WorkstationRotation, WorkstationRotationAdmin)
admin.site.register(Department, DepartmentAdmin)
admin.site.register(BusinessUnit, BusinessUnitAdmin)
admin.site.register(Enterprise,EnterpriseAdmin)

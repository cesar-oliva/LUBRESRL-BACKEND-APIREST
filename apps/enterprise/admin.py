from django.contrib import admin
from apps.enterprise.models.workstation_model import Workstation
from apps.enterprise.models.workstation_rotation_model import WorkstationRotation
from apps.enterprise.models.department_model import Department
from apps.enterprise.models.business_unit_model import BusinessUnit
from apps.enterprise.models.enterprise_model import Enterprise
from apps.enterprise.resources.business_unit_resource import BusinessUnitResource
from apps.enterprise.resources.department_resource import DepartmentResource
from apps.enterprise.resources.workstation_resource import WorkstationResource
from apps.enterprise.resources.workstation_rotation_resource import WorkstationRotationResource
from apps.enterprise.resources.enterprise_resource import EnterpriseResource
from import_export.admin import ImportExportModelAdmin
#from unfold.contrib.import_export.forms import ExportForm, ImportForm, SelectableFieldsExportForm
from unfold.admin import ModelAdmin
from unfold.contrib.filters.admin import RangeDateFilter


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
    list_display = ('description','is_active') 
    

admin.site.register(Workstation, WorkstationAdmin)
admin.site.register(WorkstationRotation, WorkstationRotationAdmin)
admin.site.register(Department, DepartmentAdmin)
admin.site.register(BusinessUnit, BusinessUnitAdmin)
admin.site.register(Enterprise,EnterpriseAdmin)
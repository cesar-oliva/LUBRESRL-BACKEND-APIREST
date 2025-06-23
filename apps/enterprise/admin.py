from django.contrib import admin
from enterprise.models.workstation import Workstation
from enterprise.models.workstationRotation import WorkstationRotation
from enterprise.models.department import Department
from enterprise.models.businessUnit import BusinessUnit
from enterprise.models.enterprise import Enterprise
#from company.models.workstationRotation import WorkstationRotation
from enterprise.resources.businessUnit import BusinessUnitResource
from enterprise.resources.department import DepartmentResource
from enterprise.resources.workstation import WorkstationResource
from enterprise.resources.workstationRotation import WorkstationRotationResource
from enterprise.resources.enterprise import EnterpriseResource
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
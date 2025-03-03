from django.contrib import admin
from company.models.workstation import Workstation
from company.models.workstationRotation import WorkstationRotation
from company.models.department import Department
from company.models.businessUnit import BusinessUnit
from company.models.company import Company
#from company.models.workstationRotation import WorkstationRotation
from company.resources.businessUnit import BusinessUnitResource
from company.resources.department import DepartmentResource
from company.resources.workstation import WorkstationResource
from company.resources.workstationRotation import WorkstationRotationResource
from company.resources.company import CompanyResource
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


class CompanyAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [CompanyResource]
    list_display = ('cuit','name','street','number','town','is_active') 

class DepartmentAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [DepartmentResource]
    list_display = ('description','is_active') 
    

admin.site.register(Workstation, WorkstationAdmin)
admin.site.register(WorkstationRotation, WorkstationRotationAdmin)
admin.site.register(Department, DepartmentAdmin)
admin.site.register(BusinessUnit, BusinessUnitAdmin)
admin.site.register(Company,CompanyAdmin)
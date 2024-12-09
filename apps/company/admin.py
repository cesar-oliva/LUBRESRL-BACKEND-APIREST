from django.contrib import admin
from company.models.workstation import Workstation
from company.models.departament import Departament
from company.models.business_unit import BusinessUnit
from company.models.company import Company
from company.models.workstation_rotation import WorkstationRotation
from company.resources.business_unit import BusinessUnitResource
from company.resources.departament import DepartamentResource
from company.resources.workstation import WorkstationResource
from company.resources.company import CompanyResource
from import_export.admin import ImportExportModelAdmin
#from unfold.contrib.import_export.forms import ExportForm, ImportForm, SelectableFieldsExportForm
from unfold.admin import ModelAdmin
from unfold.contrib.filters.admin import RangeDateFilter


class BusinessUnitAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [BusinessUnitResource]
    list_display = ('code','description','is_Active','date_creation') 
    #import_form_class = ImportForm
    #export_form_class = ExportForm
    #export_form_class = SelectableFieldsExportForm
    list_filter = [
        'description',
        ('date_creation',RangeDateFilter) 
                   ]
    list_filter_submit = True

class WorkstationAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [WorkstationResource]
    list_display = ('code','description','is_Active') 

class CompanyAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [CompanyResource]
    list_display = ('cuit','name','street','number','town','is_Active') 

class DepartamentAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [DepartamentResource]
    list_display = ('code','description','is_Active') 
    

admin.site.register(Workstation, WorkstationAdmin)
admin.site.register(Departament, DepartamentAdmin)
admin.site.register(BusinessUnit, BusinessUnitAdmin)
admin.site.register(Company,CompanyAdmin)
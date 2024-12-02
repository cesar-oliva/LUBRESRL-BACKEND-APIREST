from django.contrib import admin
from company.models.workstation import Workstation
from company.models.departament import Departament
from company.models.business_unit import BusinessUnit
from company.models.workstation_rotation import WorkstationRotation
from company.resources.business_unit import BusinessUnitResource
from company.resources.departament import DepartamentResource
from company.resources.workstation import WorkstationResource
from import_export.admin import ImportExportModelAdmin
#from unfold.contrib.import_export.forms import ExportForm, ImportForm, SelectableFieldsExportForm
from unfold.admin import ModelAdmin
from unfold.contrib.filters.admin import RangeDateFilter


class BusinessUnitAdmin(ImportExportModelAdmin, admin.ModelAdmin):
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

class WorkstationAdmin(ImportExportModelAdmin, admin.ModelAdmin):
    resource_classes = [WorkstationResource]
    list_display = ('code','description','is_Active') 

class DepartamentAdmin(ImportExportModelAdmin, admin.ModelAdmin):
    resource_classes = [DepartamentResource]
    list_display = ('code','description','is_Active') 
    

admin.site.register(Workstation, WorkstationAdmin)
admin.site.register(Departament, DepartamentAdmin)
admin.site.register(BusinessUnit, BusinessUnitAdmin)
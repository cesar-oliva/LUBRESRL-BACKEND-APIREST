from django.contrib import admin
from api.models.employee import Employee
from api.models.gender import Gender
from api.models.contract import Contract
from api.resources.employeeResource import EmployeeResource
from api.resources.genderResource import GenderResource
from api.resources.contractResource import ContractResource
from import_export.admin import ImportExportModelAdmin
# Register your models here.


class EmployeeAdmin(ImportExportModelAdmin):
    resource_classes = [EmployeeResource]
    list_display = ('dni','cuil','last_name','first_name', 'gender')
    list_select_related = True 
    readonly_fields = [
       'date_creation',
       'date_updated',
    ]
    #fields = ('first_name', 'last_name',)

class GenderAdmin(ImportExportModelAdmin):
    resource_classes = [GenderResource]
    
class ContractAdmin(ImportExportModelAdmin):
    resource_classes = [ContractResource]

admin.site.register(Employee, EmployeeAdmin)
admin.site.register(Gender, GenderAdmin)
admin.site.register(Contract, ContractAdmin)
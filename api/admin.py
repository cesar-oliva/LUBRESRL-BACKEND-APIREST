from django.contrib import admin
from api.models.employee import Employee
from api.models.gender import Gender
from api.models.workstation import Workstation
from api.models.address import Address
from api.models.departament import Departament
from api.models.typeContract import TypeContract
from api.models.businessUnit import BusinessUnit
from api.models.laborAgreement import LaborAgreement 
from api.models.socialSecurity import SocialSecurity
from api.models.workstationRotation import WorkstationRotation
from api.models.contract import Contract
from api.resources.employeeResource import EmployeeResource
from api.resources.businessUnitResource import BusinessUnitResource
from api.resources.addressResource import AddressResource
from api.resources.departamentResource import DepartamentResource
from api.resources.workstationResource import WorkstationResource
from api.resources.genderResource import GenderResource
from api.resources.typeContractResource import TypeContractResource
from api.resources.contractResource import ContractResource
from api.resources.socialSecurityResource import SocialSecurityResource
from api.resources.laborAgreementResource import LaborAgreementResource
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

class WorkstationAdmin(ImportExportModelAdmin):
    resource_classes = [WorkstationResource]

class DepartamentAdmin(ImportExportModelAdmin):
    resource_classes = [DepartamentResource]

class TypeContractAdmin(ImportExportModelAdmin):
    resource_classes = [TypeContractResource]

class AddressAdmin(ImportExportModelAdmin):
    resource_classes = [AddressResource]

class BusinessUnitAdmin(ImportExportModelAdmin):
    resource_classes = [BusinessUnitResource]

class SocialSecurityAdmin(ImportExportModelAdmin):
    resource_classes = [SocialSecurityResource]

class LaborAgreementAdmin(ImportExportModelAdmin):
    resource_classes = [LaborAgreementResource]

class WorkstationRotationInline(admin.StackedInline):
    model = WorkstationRotation
    filter_horizontal = ('id',)

admin.site.register(Employee, EmployeeAdmin)
admin.site.register(Gender, GenderAdmin)
admin.site.register(Contract, ContractAdmin)
admin.site.register(Workstation, WorkstationAdmin)
admin.site.register(Departament, DepartamentAdmin)
admin.site.register(Address, AddressAdmin)
admin.site.register(BusinessUnit, BusinessUnitAdmin)
admin.site.register(TypeContract, TypeContractAdmin)
admin.site.register(SocialSecurity, SocialSecurityAdmin)
admin.site.register(LaborAgreement, LaborAgreementAdmin)

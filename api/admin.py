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
from api.models.vacation import Vacation
from api.models.vacationTrip import VacationTrip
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
from api.resources.vacationTripResource import VacationTripResource
from api.resources.vacationResource import VacationResource
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
# Register your models here.

class EmployeeAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [EmployeeResource]
    list_display = ('cuil','last_name','first_name','phone','set_age', 'gender','status')  #muestra los campos en admin
    search_fields = ('dni','cuil') #campos para realizar busqueda
    list_filter = ('last_name','dni',) # agregar filtro
    date_hierarchy = 'date_creation' #agrega un estilo de filtrado tipo breakcump
    #exclude = ['birth_date'] #excluye el dato
    ordering = ('cuil',) #ordena por un criterio
    #list_editable = ('dni',)
    list_per_page = 10 #paginacion
    """
    fieldsets=(
        (None, {
            'fields': ('dni',)
        }),
        ('advanced options',{
            'classes' : ('collapse','wide','extrapretty'),
            'fields': ('last_name','cuil',)
        })
    )
    """
    list_select_related = True 
    readonly_fields = [
       'date_creation',
       'date_updated',
    ]
    #fields = ('first_name', 'last_name',)
    
    
    """
    def datos(self,obj):
        return obj.last_name.upper() #convierte a Mayuscula el objeto
    datos.short_description = 'last_name' #cambia el nombre de la columna
    datos.empty_value_display='???' # aparecera si el campo esta vacio
    datos.admin_order_field = 'dni' #indica el ordenamiento a traves del link en dni
    """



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

class VacationAdmin(ImportExportModelAdmin):
    resource_classes = [VacationResource]

class VacationTripAdmin(ImportExportModelAdmin):
    resource_classes = [VacationTripResource]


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
admin.site.register(Vacation, VacationAdmin)
admin.site.register(VacationTrip, VacationTripAdmin)
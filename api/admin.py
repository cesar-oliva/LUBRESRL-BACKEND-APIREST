from django.contrib import admin
from api.models.employee import Employee
from api.models.gender import Gender
from api.models.workstation import Workstation
from api.models.address import Address
from api.models.departament import Departament
from api.models.type_contract import TypeContract
from api.models.business_unit import BusinessUnit
from api.models.labor_agreement import LaborAgreement 
from api.models.social_security import SocialSecurity
from api.models.workstation_rotation import WorkstationRotation
from api.models.vacation import Vacation
from api.models.vacation_trip import VacationTrip
from api.models.contract import Contract
from api.resources.employee import EmployeeResource
from api.resources.business_unit import BusinessUnitResource
from api.resources.address import AddressResource
from api.resources.departament import DepartamentResource
from api.resources.workstation import WorkstationResource
from api.resources.gender import GenderResource
from api.resources.type_contract import TypeContractResource
from api.resources.contract import ContractResource
from api.resources.social_security import SocialSecurityResource
from api.resources.labor_agreement import LaborAgreementResource
from api.resources.vacation_trip import VacationTripResource
from api.resources.vacation import VacationResource
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
# Register your models here.

class EmployeeAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [EmployeeResource]
    list_display = ('cuil','last_name','first_name','phone','set_age', 'gender','is_Active')  #muestra los campos en admin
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
    list_display = ('cuil','last_name','first_name','type_contract','date_start','antique','date_end','is_Active')
    
    def last_name(self,obj):
        return obj.employee.last_name #convierte a Mayuscula el objeto
    
    def first_name(self,obj):
        return obj.employee.first_name #convierte a Mayuscula el objeto
    
    def type_contract(self,obj):
        return obj.typeContract.description #convierte a Mayuscula el objeto
    
    def antique(self,obj):
        return obj.get_antique() #convierte a Mayuscula el objeto
    
    def cuil(self,obj):
        return obj.employee.cuil #convierte a Mayuscula el objeto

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
from django.contrib import admin
from api.models.models_employee import Employee
from api.models.models_gender import Gender
from api.models.models_workstation import Workstation
from api.models.models_address import Address
from api.models.models_departament import Departament
from api.models.models_type_contract import TypeContract
from api.models.models_business_unit import BusinessUnit
from api.models.models_labor_agreement import LaborAgreement 
from api.models.models_social_security import SocialSecurity
from api.models.models_workstation_rotation import WorkstationRotation
from api.models.models_vacation import Vacation
from api.models.models_vacation_trip import VacationTrip
from api.models.models_contract import Contract
from api.resources.resources_employee import EmployeeResource
from api.resources.resources_business_unit import BusinessUnitResource
from api.resources.resources_address import AddressResource
from api.resources.resources_departament import DepartamentResource
from api.resources.resources_workstation import WorkstationResource
from api.resources.resources_gender import GenderResource
from api.resources.resources_type_contract import TypeContractResource
from api.resources.resources_contract import ContractResource
from api.resources.resources_social_security import SocialSecurityResource
from api.resources.resources_labor_agreement import LaborAgreementResource
from api.resources.resources_vacation_trip import VacationTripResource
from api.resources.resources_vacation import VacationResource
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
# Register your models here.

class EmployeeAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [EmployeeResource]
    list_display = ('number_file','cuil','last_name','first_name','phone','age', 'gender','is_Active')  #muestra los campos en admin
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
    def age(self,obj):
        return obj.set_age() #convierte a Mayuscula el objeto
    
    def number_file(self,obj):
        len_num = len(str(obj.id))
        print(len_num)
        return "000"+str(obj.id) #convierte a Mayuscula el objeto
    """
    def datos(self,obj):
        return obj.last_name.upper() #convierte a Mayuscula el objeto
    datos.short_description = 'last_name' #cambia el nombre de la columna
    datos.empty_value_display='???' # aparecera si el campo esta vacio
    datos.admin_order_field = 'dni' #indica el ordenamiento a traves del link en dni
    """



class GenderAdmin(ImportExportModelAdmin):
    resource_classes = [GenderResource]
    list_display = ('code','description','is_Active') 
    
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
    
    def age(self,obj):
        return obj.employee.set_age() #convierte a Mayuscula el objeto
    
    

class WorkstationAdmin(ImportExportModelAdmin):
    resource_classes = [WorkstationResource]
    list_display = ('code','description','is_Active') 

class DepartamentAdmin(ImportExportModelAdmin):
    resource_classes = [DepartamentResource]
    list_display = ('code','description','is_Active') 

class TypeContractAdmin(ImportExportModelAdmin):
    resource_classes = [TypeContractResource]
    list_display = ('code','description','is_Active') 

class AddressAdmin(ImportExportModelAdmin):
    resource_classes = [AddressResource]
    list_display = ('street','number','is_Active') 

class BusinessUnitAdmin(ImportExportModelAdmin):
    resource_classes = [BusinessUnitResource]
    list_display = ('code','description','is_Active') 

class SocialSecurityAdmin(ImportExportModelAdmin):
    resource_classes = [SocialSecurityResource]
    list_display = ('code','description','is_Active') 

class LaborAgreementAdmin(ImportExportModelAdmin):
    resource_classes = [LaborAgreementResource]
    list_display = ('code','description','is_Active') 

class VacationAdmin(ImportExportModelAdmin):
    resource_classes = [VacationResource]
    list_display = ('period','available_day','pending_day','is_Active') 

class VacationTripAdmin(ImportExportModelAdmin):
    resource_classes = [VacationTripResource]
    list_display = ('date_start','date_end','is_Active') 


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
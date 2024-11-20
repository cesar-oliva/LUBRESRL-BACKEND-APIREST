from django.contrib import admin
from rrhh.models.models_employee import Employee
from rrhh.models.models_gender import Gender
from rrhh.models.models_workstation import Workstation
from rrhh.models.models_address import Address
from rrhh.models.models_departament import Departament
from rrhh.models.models_type_of_contract import TypeOfContract
from rrhh.models.models_business_unit import BusinessUnit
from rrhh.models.models_labor_agreement import LaborAgreement 
from rrhh.models.models_social_security import SocialSecurity
from rrhh.models.models_workstation_rotation import WorkstationRotation
from rrhh.models.models_vacation import Vacation
from rrhh.models.models_vacation_trip import VacationTrip
from rrhh.models.models_contract import Contract
from rrhh.resources.resources_employee import EmployeeResource
from rrhh.resources.resources_business_unit import BusinessUnitResource
from rrhh.resources.resources_address import AddressResource
from rrhh.resources.resources_departament import DepartamentResource
from rrhh.resources.resources_workstation import WorkstationResource
from rrhh.resources.resources_gender import GenderResource
from rrhh.resources.resources_type_of_contract import TypeOfContractResource
from rrhh.resources.resources_contract import ContractResource
from rrhh.resources.resources_social_security import SocialSecurityResource
from rrhh.resources.resources_labor_agreement import LaborAgreementResource
from rrhh.resources.resources_vacation_trip import VacationTripResource
from rrhh.resources.resources_vacation import VacationResource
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



class GenderAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [GenderResource]
    list_display = ('code','description','is_Active') 
    
class ContractAdmin(ImportExportModelAdmin, ModelAdmin):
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
    
    

class WorkstationAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [WorkstationResource]
    list_display = ('code','description','is_Active') 

class DepartamentAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [DepartamentResource]
    list_display = ('code','description','is_Active') 

class TypeOfContractAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [TypeOfContractResource]
    list_display = ('code','description','is_Active') 

class AddressAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [AddressResource]
    list_display = ('street','number','is_Active') 

class BusinessUnitAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [BusinessUnitResource]
    list_display = ('code','description','is_Active') 

class SocialSecurityAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [SocialSecurityResource]
    list_display = ('code','description','is_Active') 

class LaborAgreementAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [LaborAgreementResource]
    list_display = ('code','description','is_Active') 

class VacationAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [VacationResource]
    list_display = ('period','available_day','pending_day','is_Active') 

class VacationTripAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [VacationTripResource]
    list_display = ('date_start','date_end','is_Active') 


admin.site.register(Employee, EmployeeAdmin)
admin.site.register(Gender, GenderAdmin)
admin.site.register(Contract, ContractAdmin)
admin.site.register(Workstation, WorkstationAdmin)
admin.site.register(Departament, DepartamentAdmin)
admin.site.register(Address, AddressAdmin)
admin.site.register(BusinessUnit, BusinessUnitAdmin)
admin.site.register(TypeOfContract, TypeOfContractAdmin)
admin.site.register(SocialSecurity, SocialSecurityAdmin)
admin.site.register(LaborAgreement, LaborAgreementAdmin)
admin.site.register(Vacation, VacationAdmin)
admin.site.register(VacationTrip, VacationTripAdmin)
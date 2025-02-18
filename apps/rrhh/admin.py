from django.contrib import admin
from django.utils.safestring import mark_safe
from rrhh.models.employee import Employee
from rrhh.models.type_of_contract import TypeOfContract
from rrhh.models.employment_agreement import EmploymentAgreement 
from rrhh.models.social_security import SocialSecurity
from rrhh.models.vacation_trip import VacationTrip
from rrhh.models.contract import Contract
from rrhh.resources.employee import EmployeeResource
from rrhh.resources.type_of_contract import TypeOfContractResource
from rrhh.resources.contract import ContractResource
from rrhh.resources.social_security import SocialSecurityResource
from rrhh.resources.employment_agreement import EmploymentAgreementResource
from rrhh.resources.vacation_trip import VacationTripResource
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from unfold.admin import StackedInline
# Register your models here.

class ContractInline(StackedInline):
    model = Contract
    extra = 0
    list_display = ('company', 'type_contract','employment_agreement','date_start','date_end')
    
class EmployeeAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [EmployeeResource]
    inlines = [ContractInline]
    list_display = ('cuil','last_name','first_name','phone','age', 'gender','is_Active','status')  #muestra los campos en admin
    search_fields = ('dni','cuil','last_name','first_name') #campos para realizar busqueda
    list_filter = ('last_name','dni','is_Active',) # agregar filtro
    date_hierarchy = 'date_creation' #agrega un estilo de filtrado tipo breakcump
    #exclude = ['birth_date'] #excluye el dato
    ordering = ('id','cuil',) #ordena por un criterio
    #list_editable = ('dni',)
    list_per_page = 10 #paginacion
    list_select_related = True 
    readonly_fields = [
       'date_creation',
       'date_updated',
    ]
    def status(self, obj):
        return mark_safe('<b>Success!</b>')

    status.short_description = 'Status'

    def age(self,obj):
        return obj.set_age() 
       
class ContractAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [ContractResource]
    list_display = ('number_file','cuil','last_name','first_name','type_contract','employment_agreement','date_start','date_end','antique','is_Active')
    
    def last_name(self,obj):
        return obj.employee.last_name 
    
    def first_name(self,obj):
        return obj.employee.first_name 
    
    def type_contract(self,obj):
        return obj.typeContract.description 
    
    def antique(self,obj):
        return obj.get_antique() 
    
    def cuil(self,obj):
        return obj.employee.cuil 
    
    def age(self,obj):
        return obj.employee.set_age() 
    
    def number_file(self,obj):
        return str(obj.id).zfill(4)
    
class TypeOfContractAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [TypeOfContractResource]
    list_display = ('code','description','is_Active') 

class SocialSecurityAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [SocialSecurityResource]
    list_display = ('code','description','acronym','phone','email','is_Active') 

class EmploymentAgreementAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [EmploymentAgreementResource]
    list_display = ('code','description','is_Active') 


class VacationTripAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [VacationTripResource]
    list_filter = ('period','state',) # agregar filtro
    search_fields = ('period','contract__employee__first_name', 'contract__employee__last_name') #campos para realizar busqueda
    readonly_fields = ('number_of_days_requested',)
    list_display = ('period','contract','full_name','date_start','date_end','number_of_days_requested','state','is_Active') 
    
    def full_name(self,obj):
        return obj.contract.employee.get_full_name()
    


admin.site.register(Employee, EmployeeAdmin)
admin.site.register(Contract, ContractAdmin)
admin.site.register(TypeOfContract, TypeOfContractAdmin)
admin.site.register(SocialSecurity, SocialSecurityAdmin)
admin.site.register(EmploymentAgreement, EmploymentAgreementAdmin)
admin.site.register(VacationTrip, VacationTripAdmin)
from django.contrib import admin
from django.utils.safestring import mark_safe
from rrhh.models.employee import Employee
from rrhh.models.typeOfContract import TypeOfContract
from rrhh.models.employmentAgreement import EmploymentAgreement 
from rrhh.models.socialSecurity import SocialSecurity
from rrhh.models.vacationTrip import VacationTrip
from rrhh.models.contract import Contract
from rrhh.resources.employee import EmployeeResource
from rrhh.resources.typeOfContract import TypeOfContractResource
from rrhh.resources.contract import ContractResource
from rrhh.resources.socialSecurity import SocialSecurityResource
from rrhh.resources.employmentAgreement import EmploymentAgreementResource
from rrhh.resources.vacationTrip import VacationTripResource
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from unfold.admin import StackedInline
# Register your models here.

class ContractInline(StackedInline):
    model = Contract
    extra = 0
    list_display = ('company', 'typeContract','employmentAgreement','dateStart','dateEnd')
      
class EmployeeAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [EmployeeResource]
    inlines = [ContractInline]
    list_display = ('cuil','lastName','firstName','phone','age', 'gender','isActive','status')  #muestra los campos en admin
    search_fields = ('dni','cuil','lastName','firstName') #campos para realizar busqueda
    list_filter = ('lastName','dni','isActive',) # agregar filtro
    date_hierarchy = 'dateCreation' #agrega un estilo de filtrado tipo breakcump
    #exclude = ['birth_date'] #excluye el dato
    ordering = ('cuil',) #ordena por un criterio
    #list_editable = ('dni',)
    list_per_page = 10 #paginacion
    list_select_related = True 
    readonly_fields = [
       'dateCreation',
       'dateUpdated',
    ]
    def status(self, obj):
        return mark_safe('<b>Success!</b>')

    status.short_description = 'Status'

    def age(self,obj):
        return obj.set_age() 
       
class ContractAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [ContractResource]
    list_display = ('numberFile','cuil','lastName','firstName','typeContract','dateStart','dateEnd','isActive')
    
    def lastName(self,obj):
        return obj.employee.last_name 
    
    def firstName(self,obj):
        return obj.employee.first_name 
    
    def typeContract(self,obj):
        return obj.typeContract.description 
    
    def antique(self,obj):
        return obj.get_antique() 
    
    def cuil(self,obj):
        return obj.employee.cuil 
    
    def age(self,obj):
        return obj.employee.set_age() 
    
    def numberFile(self,obj):
        return str(obj.id).zfill(4)
    
class TypeOfContractAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [TypeOfContractResource]
    list_display = ('code','description','isActive') 

class SocialSecurityAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [SocialSecurityResource]
    list_display = ('code','description','acronym','phone','email','isActive') 

class EmploymentAgreementAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [EmploymentAgreementResource]
    list_display = ('code','description','isActive') 


class VacationTripAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [VacationTripResource]
    list_filter = ('period','state',) # agregar filtro
    search_fields = ('period','contract__employee__firstName', 'contract__employee__lastName') #campos para realizar busqueda
    readonly_fields = ('numberOfDaysRequested',)
    list_display = ('period','fullName','numberOfDaysRequested','isActive') 
    
    def fullName(self,obj):
        return obj.contract.employee.getFullName()
    


admin.site.register(Employee, EmployeeAdmin)
admin.site.register(Contract, ContractAdmin)
admin.site.register(TypeOfContract, TypeOfContractAdmin)
admin.site.register(SocialSecurity, SocialSecurityAdmin)
admin.site.register(EmploymentAgreement, EmploymentAgreementAdmin)
admin.site.register(VacationTrip, VacationTripAdmin)
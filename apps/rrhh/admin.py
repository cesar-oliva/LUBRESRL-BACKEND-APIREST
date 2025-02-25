from django.contrib import admin
from django.db.models import F, Subquery, OuterRef
import os
from django.utils.safestring import mark_safe
from company.models.workstationRotation import WorkstationRotation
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
    list_display = ('number_file','company', 'typeContract','employmentAgreement','start_date','end_date')

class WorkstationRotationInlineEmployee(StackedInline):
    model = WorkstationRotation
    extra = 0
    fk_name = 'employee'  # Relacionamos WorkstationRotation con Employee

class EmployeeAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [EmployeeResource]
    inlines = [ContractInline, WorkstationRotationInlineEmployee]
    list_display = ('number_file','image_preview','cuil','last_name','first_name','phone','age', 'gender','is_active','status')  #muestra los campos en admin
    search_fields = ('dni','cuil','last_name','first_name') #campos para realizar busqueda
    list_filter = ('last_name','dni','is_active',) # agregar filtro
    date_hierarchy = 'creation_date' #agrega un estilo de filtrado tipo breakcump
    #exclude = ['birthDate'] #excluye el dato
    ordering = ('contract__id',) #ordena por un criterio
    #list_editable = ('dni',)
    list_per_page = 10 #paginacion
    list_select_related = True 
    readonly_fields = [
       'creation_date',
       'updated_date',
    ]
    def status(self, obj):
        return mark_safe('<b>Success!</b>')

    status.short_description = 'Status'

    def age(self,obj):
        return obj.set_age() 
    
    def number_file(self, obj):
        contract = obj.contract_set.filter(is_active=True).first()
        if contract:
            return str(contract.id).zfill(4)
        return "Sin contrato"

    number_file.short_description = 'Legajo'


    def get_queryset(self, request):
        queryset = super().get_queryset(request)
        active_contracts = Contract.objects.filter(
            employee=OuterRef('pk'),
            is_active=True
        ).order_by('-start_date')
        
        queryset = queryset.annotate(
            legajo=Subquery(active_contracts.values('id')[:1])  
        ).filter(
            contract__is_active=True 
        ).distinct()

        return queryset
    
    
    def image_preview(self, obj):
        baseUrl = os.getenv("BASE_URL") 
        
        if obj.employee_image:  
            return mark_safe(f'<img src="{baseUrl}{obj.employee_image.url}" width="50" height="50" />')
        return "No Image"  

    image_preview.short_description = 'Foto' 
    image_preview.allow_tags = True  
    
           
class ContractAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [ContractResource]
    list_display = ('number_file','cuil','last_name','first_name','type_contract','employment_agreement','social_security','antique','start_date','end_date','is_active')
    
    
    def last_name(self,obj):
        return obj.employee.last_name 
    
    last_name.short_description = 'apellidos'
    
    def first_name(self,obj):
        return obj.employee.first_name 
    
    first_name.short_description = 'nombres'
    
    def type_contract(self,obj):
        return obj.typeContract.description 
    
    def antique(self,obj):
        return obj.get_antique() 
    
    antique.short_description = 'antiguedad'
    
    def cuil(self,obj):
        return obj.employee.cuil 
    
    def age(self,obj):
        return obj.employee.setAge() 
    
    def number_file(self,obj):
        return str(obj.id).zfill(4)

    number_file.short_description = 'legajo'
    
class TypeOfContractAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [TypeOfContractResource]
    list_display = ('code','description','is_active') 

class SocialSecurityAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [SocialSecurityResource]
    list_display = ('code','description','acronym','phone','email','is_active') 

class EmploymentAgreementAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [EmploymentAgreementResource]
    list_display = ('code','description','is_active') 


class VacationTripAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [VacationTripResource]
    list_filter = ('period','state',) # agregar filtro
    search_fields = ('period','contract__employee__first_name', 'contract__employee__last_name') #campos para realizar busqueda
    readonly_fields = ('number_of_days_requested',)
    list_display = ('period','full_name','number_of_days_requested','is_active') 
    
    def full_name(self,obj):
        return obj.contract.employee.get_full_name()
    


admin.site.register(Employee, EmployeeAdmin)
admin.site.register(Contract, ContractAdmin)
admin.site.register(TypeOfContract, TypeOfContractAdmin)
admin.site.register(SocialSecurity, SocialSecurityAdmin)
admin.site.register(EmploymentAgreement, EmploymentAgreementAdmin)
admin.site.register(VacationTrip, VacationTripAdmin)
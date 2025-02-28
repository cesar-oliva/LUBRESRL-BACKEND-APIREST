from django.contrib import admin
from django.db.models import F, Subquery, OuterRef
import os
from django.utils.translation import gettext_lazy as _
from django.contrib.admin import SimpleListFilter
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
from django.conf.locale.es import formats as es_formats

es_formats.DATETIME_FORMAT = "F Y"

class ContractInline(StackedInline):
    model = Contract
    extra = 0
    list_display = ('number_file','company', 'typeContract','employmentAgreement','start_date','end_date','is_active')

class WorkstationRotationInlineEmployee(StackedInline):
    model = WorkstationRotation
    extra = 0
    fk_name = 'employee'  

class EmployeeAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [EmployeeResource]
    inlines = [ContractInline, WorkstationRotationInlineEmployee]
    list_display = ('dni','image_preview','last_name','first_name','birthday','gender','phone','age')  #muestra los campos en admin
    search_fields = ('dni','cuil','last_name','first_name') 
    list_filter = ('is_active',) 
    ordering = ('contract__id',) 
    list_per_page = 10 
    list_select_related = True 
    readonly_fields = [
       'creation_date',
       'updated_date',
    ]
    
    def age(self,obj):
        return obj.set_age() 
    age.short_description = 'edad'
    
    def birthday(self, obj):
        return obj.birth_date.strftime('%d/%m/%Y')
    birthday.short_description = 'nacimiento'
    
    def image_preview(self, obj):
        return obj.image_preview 
    image_preview.short_description = 'foto'
    
class ContractAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [ContractResource]
    list_display = ('number_file','company','image_preview','cuil','full_name','age','antique','is_active')
    search_fields = ('number_file',) #campos para realizar busqueda
    list_per_page = 10 
    date_hierarchy = 'start_date' 
    
    def full_name(self,obj):
        return obj.employee.get_full_name()   
    full_name.short_description = 'nombre completo'

    def antique(self,obj):
        return obj.get_antique 
    antique.short_description = 'antiguedad'
    
    def cuil(self,obj):
        return obj.employee.cuil 
    
    def age(self,obj):
        return obj.employee.set_age() 
    
    def number_file(self,obj):
        return str(obj.number_file)
    number_file.short_description = 'legajo'
    
    def image_preview(self, obj):
        return obj.employee.image_preview  
    image_preview.short_description = 'Foto' 
    image_preview.allow_tags = True
    
    def get_search_results(self, request, queryset, search_term):
        is_active = request.GET.get('is_active')
        if is_active is None:  
            queryset = queryset.filter(is_active=True)
        return super().get_search_results(request, queryset, search_term)
    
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
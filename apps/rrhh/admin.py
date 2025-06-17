""" from django.contrib import admin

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
        return str(obj.get_number_file)
    number_file.short_description = 'legajo'
    
    def image_preview(self, obj):
        return obj.employee.get_image_preview  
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
admin.site.register(VacationTrip, VacationTripAdmin) """

from rrhh.admin import *
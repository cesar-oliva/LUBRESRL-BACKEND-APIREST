from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin, StackedInline
from apps.enterprise.models.workstationRotation import WorkstationRotation
from apps.rrhh.resources.contract import ContractResource
from apps.rrhh.admin.mixinsAdmin import (ContractAdminMixin, PersonAdminMixin,ImagePreviewMixin)
from apps.rrhh.utils.simpleListFilterUtil import IsActiveFilter
from apps.rrhh.services.contractService import ContractService
from apps.tenant.admin.admin_sites import tenant_admin_site
from apps.rrhh.models.contract import Contract

class WorkstationRotationInlineContract(StackedInline):
    model = WorkstationRotation
    extra = 0
    fk_name = 'contract'

@admin.register(Contract, site=tenant_admin_site)
class ContractAdmin(ImportExportModelAdmin, ModelAdmin, ContractAdminMixin, PersonAdminMixin):
    resource_classes = [ContractResource]
    inlines = [WorkstationRotationInlineContract]
    list_display = ('number_file','enterprise','type_contract','image_preview','cuil','full_name','employment_agreement','antique','is_active')
    search_fields = ('employee__first_name','employee__last_name','employee__cuil',) 
    list_per_page = 10 
    ordering = ('id',)
    date_hierarchy = 'start_date' 
    list_filter = (IsActiveFilter,'employment_agreement',) 
        
    def full_name(self, obj):
        return obj.employee.get_full_name()
    full_name.short_description = "Nombre completo"
    
    def number_file(self, obj):
        return obj.get_number_file
    number_file.short_description = "Legajo"
        
    def antique(self, obj):
        return ContractService.get_antique(obj)
    antique.short_description = 'Antiguedad'
    

    

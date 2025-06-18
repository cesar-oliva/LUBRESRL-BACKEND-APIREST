from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from rrhh.resources.contract import ContractResource
from rrhh.admin.mixins import (ContractAdminMixin, PersonAdminMixin)
from rrhh.utils.simpleListFilter import IsActiveFilter


class ContractAdmin(ImportExportModelAdmin, ModelAdmin, ContractAdminMixin, PersonAdminMixin):
    resource_classes = [ContractResource]
    list_display = ('number_file','company','image_preview','cuil','full_name','employment_agreement','antique','is_active')
    search_fields = ('number_file',) 
    list_per_page = 10 
    ordering = ('id',)
    date_hierarchy = 'start_date' 
    list_filter = (IsActiveFilter,) 
        
    def full_name(self, obj):
        return obj.employee.get_full_name()
    full_name.short_description = "Nombre completo"
    
    def image_preview(self, obj):
        return obj.employee.get_image_preview
    image_preview.short_description = 'Foto'
    
    
    

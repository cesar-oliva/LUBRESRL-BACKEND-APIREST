from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from apps.tenant.resources.tenant_resource import TenantResource

class TenantAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [TenantResource]
    list_display = ('cuit','name','db_alias','db_name','db_user','is_active') 
    search_fields = ('cuit', 'name', 'db_alias', 'db_name', 'db_user')
    list_per_page = 10

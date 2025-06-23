from django.contrib import admin
from apps.tenant.models.tenant_model import Tenant
from apps.tenant.resources.tenant_resource import TenantResource
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from unfold.contrib.filters.admin import RangeDateFilter
from django.contrib.auth.models import User, Group
from django.contrib.auth.admin import UserAdmin, GroupAdmin
from apps.tenant.admin.admin_sites import tenant_admin_site


class TenantAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [TenantResource]
    list_display = ('cuit','name','database_name','db_name','encrypted_password','db_host','db_port','is_active','creation_date') 

    list_filter = [
        'name',
        ('creation_date',RangeDateFilter) 
                   ]
    list_filter_submit = True


admin.site.register(Tenant, TenantAdmin)
tenant_admin_site.register(User, UserAdmin)
tenant_admin_site.register(Group, GroupAdmin)


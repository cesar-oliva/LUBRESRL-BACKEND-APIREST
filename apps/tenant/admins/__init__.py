from django.contrib import admin
from apps.tenant.models.tenant_model import Tenant
from apps.tenant.admins.tenant_admin import TenantAdmin


def safe_register(model, admin_class):
    try:
        admin.site.register(model, admin_class)
    except admin.sites.AlreadyRegistered:
        pass


safe_register(Tenant, TenantAdmin)

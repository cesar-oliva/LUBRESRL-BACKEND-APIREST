from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from apps.tenant.resources.tenant_resource import TenantResource
from apps.tenant.models.tenant_model import Tenant
from apps.tenant.utils.tenant_context_util import getCurrentTenant
from django.db import connection


@admin.register(Tenant)
class TenantAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [TenantResource]
    list_display = (
        "cuit",
        "company",
        "db_alias",
        "db_name",
        "db_user",
        "is_active",
        "masked_password",
    )
    search_fields = ("cuit", "company", "db_alias", "db_name", "db_user")
    list_per_page = 10

    def has_module_permission(self, request):
        return getCurrentTenant() == "default"

    def has_view_permission(self, request, obj=None):
        return getCurrentTenant() == "default"

    def masked_password(self, obj):
        return "*" * 10

    masked_password.short_description = "Contraseña"

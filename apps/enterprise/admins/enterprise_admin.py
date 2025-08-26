from django.contrib import admin
""" from apps.enterprise.models.enterprise_model import Enterprise
from apps.enterprise.resources.enterprise_resource import EnterpriseResource
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin


@admin.register(Enterprise)
class EnterpriseAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [EnterpriseResource]
    list_display = ("cuit", "name", "street", "number", "town", "is_active") """

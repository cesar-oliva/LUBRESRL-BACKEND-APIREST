from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from apps.common.models.authority_model import Authority
from apps.common.resources.authority_resource import AuthorityResource

@admin.register(Authority)
class AuthorityAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [AuthorityResource]
    list_display = ("id","acronym", "name","jurisdiction")
    search_fields = ("name","acronym",)
    

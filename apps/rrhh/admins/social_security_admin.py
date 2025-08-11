from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from apps.rrhh.resources.social_security_resource import SocialSecurityResource


class SocialSecurityAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [SocialSecurityResource]
    list_display = (
        "code",
        "description",
        "acronym",
        "phone",
        "email",
        "is_active",
    )

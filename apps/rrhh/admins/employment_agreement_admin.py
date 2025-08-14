from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from apps.rrhh.resources.employment_agreement_resource import (
    EmploymentAgreementResource,
)
from apps.rrhh.models.employment_agreement_model import EmploymentAgreement


@admin.register(EmploymentAgreement)
class EmploymentAgreementAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [EmploymentAgreementResource]
    list_display = ("code", "description", "is_active")

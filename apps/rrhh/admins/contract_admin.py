from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin, StackedInline
from apps.rrhh.resources.contract_resource import ContractResource
from apps.rrhh.admins.mixins_admin import (
    ContractAdminMixin,
    PersonAdminMixin,
    ImagePreviewMixin,
)
from apps.common.utils.simple_list_filter_util import IsActiveFilter
from apps.rrhh.services.contract_service import ContractService
from apps.rrhh.models.contract_model import Contract


@admin.register(Contract)
class ContractAdmin(
    ImportExportModelAdmin, ModelAdmin, ContractAdminMixin, PersonAdminMixin
):
    resource_classes = [ContractResource]
    # inlines = [WorkstationRotationInlineContract]
    readonly_fields = ("employee_record_number",)
    list_display = (
        "employee_record_number",
        "business_unit",
        "type_contract",
        "image_preview",
        "cuil",
        "full_name",
        "employment_agreement",
        "antique",
        "is_active",
    )
    search_fields = (
        "employee__first_name",
        "employee__last_name",
        "employee__cuil",
    )
    list_per_page = 10
    ordering = ("id",)
    date_hierarchy = "start_date"
    list_filter = (
        IsActiveFilter,
        "employment_agreement",
    )

    def full_name(self, obj):
        return obj.employee.get_full_name()

    full_name.short_description = "Nombre completo"

    def antique(self, obj):
        return ContractService.get_antique(obj)

    antique.short_description = "Antiguedad"

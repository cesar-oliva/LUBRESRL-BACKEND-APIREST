from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from apps.rrhh.resources.employee_resource import EmployeeResource
from apps.rrhh.models.employee_model import Employee
from apps.rrhh.admins.mixins_admin import PersonAdminMixin


@admin.register(Employee)
class EmployeeAdmin(ImportExportModelAdmin, ModelAdmin, PersonAdminMixin):
    resource_classes = [EmployeeResource]
    list_display = (
        "dni",
        "image_preview",
        "last_name",
        "first_name",
        "birthday",
        "gender",
        "phone",
        "age",
    )
    search_fields = ("dni", "cuil", "last_name", "first_name")
    list_filter = ("is_active",)
    ordering = ("contract__id",)
    list_per_page = 10
    list_select_related = True
    readonly_fields = ("creation_date", "updated_date")

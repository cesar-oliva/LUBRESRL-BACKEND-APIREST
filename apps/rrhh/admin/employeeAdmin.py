from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin, StackedInline
from company.models.workstationRotation import WorkstationRotation
from rrhh.models.contract import Contract
from rrhh.resources.employee import EmployeeResource
from rrhh.admin.mixinsAdmin import (PersonAdminMixin,ImagePreviewMixin)

class ContractInline(StackedInline):
    model = Contract
    extra = 0
    list_display = ('number_file','company', 'typeContract','employmentAgreement','start_date','end_date','is_active')


class WorkstationRotationInlineEmployee(StackedInline):
    model = WorkstationRotation
    extra = 0
    fk_name = 'employee'

class EmployeeAdmin(ImportExportModelAdmin, ModelAdmin, PersonAdminMixin):
    resource_classes = [EmployeeResource]
    inlines = [ContractInline, WorkstationRotationInlineEmployee]
    list_display = ('dni', 'image_preview', 'last_name', 'first_name', 'birthday', 'gender', 'phone', 'age')
    search_fields = ('dni', 'cuil', 'last_name', 'first_name')
    list_filter = ('is_active',)
    ordering = ('contract__id',)
    list_per_page = 10
    list_select_related = True
    readonly_fields = ('creation_date', 'updated_date')

   


from django.contrib import admin
from apps.enterprise.models.business_unit_model import BusinessUnit
from apps.enterprise.resources.business_unit_resource import BusinessUnitResource
from import_export.admin import ImportExportModelAdmin
from unfold.admin import ModelAdmin
from unfold.contrib.filters.admin import RangeDateFilter

@admin.register(BusinessUnit)
class BusinessUnitAdmin(ImportExportModelAdmin, ModelAdmin):
    resource_classes = [BusinessUnitResource]
    list_display = ('description','is_active','creation_date') 
    #import_form_class = ImportForm
    #export_form_class = ExportForm
    #export_form_class = SelectableFieldsExportForm
    list_filter = [
        'description',
        ('creation_date',RangeDateFilter) 
                   ]
    list_filter_submit = True

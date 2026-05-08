from django.contrib import admin
from unfold.admin import ModelAdmin
from import_export.admin import ImportExportModelAdmin
from apps.rrhh.models.business_unit_sequence_model import (
    BusinessUnitSequence,
)



@admin.register(BusinessUnitSequence)
class BusinessUnitSequenceAdmin(ImportExportModelAdmin, ModelAdmin):

    list_display = (
        "business_unit",
        "start_number",
        "end_number",
        "current_number",
    )
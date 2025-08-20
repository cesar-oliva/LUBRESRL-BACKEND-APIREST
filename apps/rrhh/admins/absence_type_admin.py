from django.contrib import admin
from unfold.admin import ModelAdmin
from import_export.admin import ImportExportModelAdmin
from apps.rrhh.models.absence_type_model import AbsenceType



@admin.register(AbsenceType)
class AbsenceTypeAdmin(
    ImportExportModelAdmin, ModelAdmin
):
    #resource_classes = [AbsenceResource]
    list_display = (
        "name",
        "description",
        "requires_justification",
        "legal_mandated",
        "paid",
        "requires_approval",
        "deducts_from_vacation",
        "affects_attendance_bonus",
        "affects_bonus",
    )
  
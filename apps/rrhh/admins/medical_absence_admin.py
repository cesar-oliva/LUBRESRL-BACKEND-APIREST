from django.contrib import admin
from unfold.admin import ModelAdmin
from import_export.admin import ImportExportModelAdmin
from apps.rrhh.models.medical_absence_model import MedicalAbsence



@admin.register(MedicalAbsence)
class AbsenceAdmin(
    ImportExportModelAdmin, ModelAdmin
):
    #resource_classes = [AbsenceResource]
    list_display = (
        "contract",
        "absence_type",
        "start_date",
        "end_date",
        "justification",
        "status",
        "pdf_file",
    )
  
    search_fields = (
        "contract__employee__first_name",
        "contract__employee__last_name",
        "contract__employee__cuil",
    )
    list_per_page = 10
    ordering = ("id",)
    date_hierarchy = "start_date"




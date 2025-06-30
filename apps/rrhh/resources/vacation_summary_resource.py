from import_export import resources
from apps.rrhh.models.vacation_summary_model import VacationSummary

class VacationSummaryResource(resources.ModelResource):

    class Meta:
        model = VacationSummary
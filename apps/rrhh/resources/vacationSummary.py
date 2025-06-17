from import_export import resources
from rrhh.models.vacationSummary import VacationSummary

class VacationSummaryResource(resources.ModelResource):

    class Meta:
        model = VacationSummary
from import_export import resources
from rrhh.models.vacationTrip import VacationTrip

class VacationTripResource(resources.ModelResource):

    class Meta:
        model = VacationTrip
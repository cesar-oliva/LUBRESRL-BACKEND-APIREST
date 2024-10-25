from import_export import resources
from api.models.vacationTrip import VacationTrip

class VacationTripResource(resources.ModelResource):

    class Meta:
        model = VacationTrip
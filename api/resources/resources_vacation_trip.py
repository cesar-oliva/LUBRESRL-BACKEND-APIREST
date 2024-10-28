from import_export import resources
from api.models.models_vacation_trip import VacationTrip

class VacationTripResource(resources.ModelResource):

    class Meta:
        model = VacationTrip
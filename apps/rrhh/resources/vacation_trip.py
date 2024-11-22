from import_export import resources
from rrhh.models.vacation_trip import VacationTrip

class VacationTripResource(resources.ModelResource):

    class Meta:
        model = VacationTrip
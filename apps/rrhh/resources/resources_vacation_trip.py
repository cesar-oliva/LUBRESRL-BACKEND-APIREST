from import_export import resources
from rrhh.models.models_vacation_trip import VacationTrip

class VacationTripResource(resources.ModelResource):

    class Meta:
        model = VacationTrip
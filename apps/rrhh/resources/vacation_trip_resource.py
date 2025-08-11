from import_export import resources
from apps.rrhh.models.vacation_trip_model import VacationTrip


class VacationTripResource(resources.ModelResource):

    class Meta:
        model = VacationTrip

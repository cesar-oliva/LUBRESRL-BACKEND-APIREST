from apps.rrhh.models.vacationTrip import VacationTrip

class VacationTripRepository:

    @staticmethod
    def get_all():
        return VacationTrip.objects.all()
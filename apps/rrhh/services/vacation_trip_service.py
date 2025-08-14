from rrhh.repositories.vacation_trip_repository import VacationTripRepository


class VacationTripService:

    @staticmethod
    def get_all_vacation_trips():
        return VacationTripRepository.get_all()

    @staticmethod
    def calculate_total_requested_days_value(vacation_trip):
        """Devuelve la cantidad de dias requeridos de vacaciones de acuerdo a la fecha solicitada"""
        total_days = 0
        for trip in VacationTripRepository.get_requested_trips(
            vacation_trip
        ):
            if trip.start_date and trip.end_date:
                total_days += (trip.end_date - trip.start_date).days + 1
        return total_days

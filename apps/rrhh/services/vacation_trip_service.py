from apps.rrhh.repositories.vacation_trip_repository import VacationTripRepository


class VacationTripService:

    @staticmethod
    def get_all_vacation_trips():
        return VacationTripRepository.get_all()

    @staticmethod
    def number_of_days_requested(vacation_trip):
        if not vacation_trip.start_date or not vacation_trip.end_date:
            return 0
        return (vacation_trip.end_date - vacation_trip.start_date).days + 1

    @staticmethod
    def calculate_total_requested_days_value(vacation_summary):
        """Devuelve la cantidad de dias requeridos de vacaciones de acuerdo a la fecha solicitada"""
        total_days = 0
        for trip in VacationTripRepository.get_requested_trips(vacation_summary):
            if trip.start_date and trip.end_date:
                total_days += (trip.end_date - trip.start_date).days + 1
        return total_days

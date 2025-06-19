from rrhh.repositories.vacationTripRepository import VacationTripRepository


class VacationTripService:

    @staticmethod
    def get_all_vacation_trips():
        return VacationTripRepository.get_all()
    
    @staticmethod
    def get_number_of_days_requested(vacationTrip):
        return (vacationTrip.end_date - vacationTrip.start_date).days + 1
    
    @staticmethod
    def get_employee_full_name(vacation_summary):
        try:
            return vacation_summary.contract.employee.get_full_name()
        except AttributeError:
            return "-"


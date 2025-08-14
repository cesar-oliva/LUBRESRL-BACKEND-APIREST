from apps.rrhh.repositories.employee_repository import EmployeeRepository


class EmployeeService:

    @staticmethod
    def get_all_employees():
        return EmployeeRepository.get_all()

    @staticmethod
    def get_active_employee_count():
        return EmployeeRepository.count_active()

    @staticmethod
    def get_employee_count_by_gender():
        return EmployeeRepository.count_by_gender()

    @staticmethod
    def get_total_employee_count():
        return EmployeeRepository.count_all()

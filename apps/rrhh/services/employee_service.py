from django.db.models import QuerySet

from apps.rrhh.models.employee_model import Employee
from apps.rrhh.repositories.employee_repository import EmployeeRepository
from apps.tenant.utils.tenant_context_util import getCurrentTenant


class EmployeeService:
    @staticmethod
    def get_all_employees() -> QuerySet[Employee]:
        return EmployeeRepository(getCurrentTenant()).get_all()

    @staticmethod
    def get_active_employee_count() -> int:
        return EmployeeRepository(getCurrentTenant()).count_active()

    @staticmethod
    def get_employee_count_by_gender() -> dict[str, int]:
        return EmployeeRepository(getCurrentTenant()).count_by_gender()

    @staticmethod
    def get_total_employee_count() -> int:
        return EmployeeRepository(getCurrentTenant()).count_all()

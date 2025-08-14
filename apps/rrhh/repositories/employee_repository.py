from apps.rrhh.models.employee_model import Employee
from django.db.models import QuerySet
from apps.tenant.utils.tenant_context_util import getCurrentTenant


class EmployeeRepository:

    @staticmethod
    def get_all() -> QuerySet:
        return Employee.objects.using(getCurrentTenant()).all()

    @staticmethod
    def get_all_active() -> QuerySet:
        return Employee.objects.using(getCurrentTenant()).filter(
            is_active=True
        )

    @staticmethod
    def count_active() -> int:
        return (
            Employee.objects.using(getCurrentTenant())
            .filter(is_active=True)
            .count()
        )

    @staticmethod
    def count_by_gender() -> dict:
        return {
            "male": Employee.objects.using(getCurrentTenant())
            .filter(gender_id=2, is_active=True)
            .count(),
            "female": Employee.objects.using(getCurrentTenant())
            .filter(gender_id=1, is_active=True)
            .count(),
        }

    @staticmethod
    def count_all() -> int:
        return Employee.objects.using(getCurrentTenant()).count()

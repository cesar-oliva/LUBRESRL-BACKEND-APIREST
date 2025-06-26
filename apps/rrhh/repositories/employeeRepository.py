from apps.rrhh.models.employee import Employee
from django.db.models import QuerySet
from apps.tenant.utils.tenant_context import get_current_tenant

class EmployeeRepository:
    
    @staticmethod
    def get_all() -> QuerySet:
        return Employee.objects.using(get_current_tenant()).all()

    @staticmethod
    def get_all_active() -> QuerySet:
        return Employee.objects.using(get_current_tenant()).filter(is_active=True)

    @staticmethod
    def count_active() -> int:
        return Employee.objects.using(get_current_tenant()).filter(is_active=True).count()

    @staticmethod
    def count_by_gender() -> dict:
        return {
            'male': Employee.objects.using(get_current_tenant()).filter(gender_id=2, is_active=True).count(),
            'female': Employee.objects.using(get_current_tenant()).filter(gender_id=1, is_active=True).count(),
        }

    @staticmethod
    def count_all() -> int:
        return Employee.objects.using(get_current_tenant()).count()

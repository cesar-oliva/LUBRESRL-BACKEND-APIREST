from apps.rrhh.models.employee_model import Employee
from django.db.models import QuerySet


class EmployeeRepository:
    def __init__(self, db_alias: str) -> None:
        self.db_alias = db_alias

    def get_all(self) -> QuerySet[Employee]:
        return Employee.objects.using(self.db_alias).all()

    def get_all_active(self) -> QuerySet[Employee]:
        return Employee.objects.using(self.db_alias).filter(is_active=True)

    def count_active(self) -> int:
        return (
            Employee.objects.using(self.db_alias).filter(is_active=True).count()
        )

    def count_by_gender(self) -> dict[str, int]:
        return {
            "male": Employee.objects.using(self.db_alias)
            .filter(gender_id=2, is_active=True)
            .count(),
            "female": Employee.objects.using(self.db_alias)
            .filter(gender_id=1, is_active=True)
            .count(),
        }

    def count_all(self) -> int:
        return Employee.objects.using(self.db_alias).count()

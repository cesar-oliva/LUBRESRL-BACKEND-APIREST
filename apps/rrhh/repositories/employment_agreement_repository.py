from apps.rrhh.models.employment_agreement_model import EmploymentAgreement
from django.db.models import QuerySet


class EmploymentAgreementRepository:
    def __init__(self, db_alias: str) -> None:
        self.db_alias = db_alias

    def get_all(self) -> QuerySet[EmploymentAgreement]:
        return EmploymentAgreement.objects.using(self.db_alias).all()

    def get_active(self) -> QuerySet[EmploymentAgreement]:
        return EmploymentAgreement.objects.using(self.db_alias).filter(
            is_active=True
        )

    def count_all(self) -> int:
        return EmploymentAgreement.objects.using(self.db_alias).count()

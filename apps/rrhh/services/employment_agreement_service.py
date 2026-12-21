from django.db.models import QuerySet

from apps.rrhh.models.employment_agreement_model import EmploymentAgreement
from apps.rrhh.repositories.employment_agreement_repository import (
    EmploymentAgreementRepository,
)
from apps.tenant.utils.tenant_context_util import getCurrentTenant


class EmploymentAgreementService:
    @staticmethod
    def get_all_agreements() -> QuerySet[EmploymentAgreement]:
        return EmploymentAgreementRepository(getCurrentTenant()).get_all()

    @staticmethod
    def get_active_agreements() -> QuerySet[EmploymentAgreement]:
        return EmploymentAgreementRepository(getCurrentTenant()).get_active()

    @staticmethod
    def get_agreement_count() -> int:
        return EmploymentAgreementRepository(getCurrentTenant()).count_all()

from apps.rrhh.models.employment_agreement_model import EmploymentAgreement
from django.db.models import Count
from datetime import date
from apps.tenant.utils.tenant_context_util import getCurrentTenant


class EmploymentAgreementRepository:

    @staticmethod
    def get_all():
        return EmploymentAgreement.objects.using(getCurrentTenant()).all()

    @staticmethod
    def get_active():
        return EmploymentAgreement.objects.using(getCurrentTenant()).filter(
            is_active=True
        )

    @staticmethod
    def count_all():
        return EmploymentAgreement.objects.using(getCurrentTenant()).count()

from apps.rrhh.models.vacation_summary_model import VacationSummary
from apps.rrhh.models.contract_model import Contract
from apps.tenant.utils.tenant_context_util import getCurrentTenant



class VacationSummaryRepository:

    @staticmethod
    def get_all():
        return VacationSummary.objects.using(getCurrentTenant()).all()

    @staticmethod
    def get_active_contracts():
        return Contract.objects.using(getCurrentTenant()).filter(
            is_active=True
        )

    @staticmethod
    def update_or_create_summary(contract, period, total_days):
        return VacationSummary.objects.using(
            getCurrentTenant()
        ).update_or_create(
            contract=contract,
            period=period,
            defaults={"total_vacation_days": total_days},
        )


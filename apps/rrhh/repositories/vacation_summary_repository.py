from apps.rrhh.models.vacation_summary_model import VacationSummary
from apps.rrhh.models.contract_model import Contract
from django.db.models import QuerySet


class VacationSummaryRepository:
    def __init__(self, db_alias: str) -> None:
        self.db_alias = db_alias

    def get_all(self) -> QuerySet[VacationSummary]:
        return VacationSummary.objects.using(self.db_alias).all()

    def get_active_contracts(self) -> QuerySet[Contract]:
        return Contract.objects.using(self.db_alias).filter(
            is_active=True
        )

    def update_or_create_summary(
        self, contract: Contract, period: str, total_days: int
    ) -> tuple[VacationSummary, bool]:
        return VacationSummary.objects.using(self.db_alias).update_or_create(
            contract=contract,
            period=period,
            defaults={"total_vacation_days": total_days},
        )

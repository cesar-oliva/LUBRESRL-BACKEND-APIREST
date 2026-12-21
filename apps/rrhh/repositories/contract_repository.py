from datetime import date
from typing import Any

from django.db import models
from django.db.models import QuerySet

from apps.rrhh.models.contract_model import Contract


class ContractRepository:
    def __init__(self, db_alias: str) -> None:
        self.db_alias = db_alias

    def get_all(self) -> QuerySet[Contract]:
        return Contract.objects.using(self.db_alias).all()

    def get_active(self) -> QuerySet[Contract]:
        return Contract.objects.using(self.db_alias).filter(is_active=True)

    def count_all(self) -> int:
        return Contract.objects.using(self.db_alias).count()

    def get_by_type(self, type_id: int) -> QuerySet[Contract]:
        return Contract.objects.using(self.db_alias).filter(
            type_contract_id=type_id
        )

    def get_expired(self) -> QuerySet[Contract]:
        today = date.today()
        return Contract.objects.using(self.db_alias).filter(
            end_date__lt=today
        )

    def get_active_between_dates(self, start: date, end: date) -> QuerySet[Contract]:
        return Contract.objects.using(self.db_alias).filter(
            is_active=True, start_date__gte=start, end_date__lte=end
        )

    def count_by_status(self) -> QuerySet[dict[str, Any]]:
        return (
            Contract.objects.using(self.db_alias)
            .values("is_active")
            .annotate(count=models.Count("id"))
        )

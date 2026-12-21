from django.db.models import QuerySet

from apps.common.models.address_model import Address
from apps.common.repositories.common_repository import CommonRepository


class AddressRepository(CommonRepository[Address]):
    def __init__(self, db_alias: str) -> None:
        super().__init__(Address, db_alias)

    def queryset(self) -> QuerySet[Address]:
        return super().queryset().select_related(
            "town__city__state__country"
        )

from typing import Type, TypeVar

from django.db.models import Model, QuerySet

from apps.common.abstracts.repository_django_base_abstract import (
    DjangoRepository,
)
from apps.common.models.town_model import Town

T = TypeVar("T", bound=Model)


class CommonRepository(DjangoRepository[T]):
    def __init__(self, model: Type[T], db_alias: str) -> None:
        super().__init__(model, db_alias)


class TownRepository(CommonRepository[Town]):
    def __init__(self, db_alias: str) -> None:
        super().__init__(Town, db_alias)

    def queryset(self) -> QuerySet[Town]:
        return super().queryset().select_related("city__state__country")

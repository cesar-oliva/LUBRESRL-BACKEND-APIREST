from typing import Type, TypeVar

from django.db.models import Model
from apps.common.models.town_model import Town

from apps.common.repositories.common_repository import (
    CommonRepository,
    TownRepository,
)
from apps.common.services.django_model_service import DjangoModelService

T = TypeVar("T", bound=Model)


class CommonModelService(DjangoModelService[T]):
    def __init__(self, model: Type[T], db_alias: str) -> None:
        super().__init__(CommonRepository(model, db_alias))


class TownService(DjangoModelService[Town]):
    def __init__(self, db_alias: str) -> None:
        super().__init__(TownRepository(db_alias))

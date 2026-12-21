from typing import Type, TypeVar

from django.db.models import Model

from apps.common.abstracts.repository_django_base_abstract import (
    DjangoRepository,
)

T = TypeVar("T", bound=Model)


class EnterpriseRepository(DjangoRepository[T]):
    def __init__(self, model: Type[T], db_alias: str) -> None:
        super().__init__(model, db_alias)

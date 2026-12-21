from typing import Type, TypeVar

from django.db.models import Model

from apps.common.services.django_model_service import DjangoModelService
from apps.enterprise.repositories.enterprise_repository import (
    EnterpriseRepository,
)

T = TypeVar("T", bound=Model)


class EnterpriseModelService(DjangoModelService[T]):
    def __init__(self, model: Type[T], db_alias: str) -> None:
        super().__init__(EnterpriseRepository(model, db_alias))

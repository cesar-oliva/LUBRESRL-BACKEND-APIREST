from typing import Any, Generic, TypeVar

from django.db.models import Model, QuerySet

from apps.common.abstracts.repository_django_base_abstract import (
    DjangoRepository,
)

T = TypeVar("T", bound=Model)


class DjangoModelService(Generic[T]):
    """Application service delegating persistence to an injected repository."""

    def __init__(self, repository: DjangoRepository[T]) -> None:
        self.repository = repository

    def queryset(self) -> QuerySet[T]:
        return self.repository.queryset()

    def create(self, **validated_data: Any) -> T:
        return self.repository.create(**validated_data)

    def update(self, instance: T, **validated_data: Any) -> T:
        return self.repository.update(instance, **validated_data)

    def delete(self, instance: T) -> None:
        self.repository.delete(instance)

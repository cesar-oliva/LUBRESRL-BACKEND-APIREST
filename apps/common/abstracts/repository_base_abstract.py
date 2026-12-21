from abc import ABC, abstractmethod
from typing import Any, Generic, TypeVar

from django.db.models import Model

T = TypeVar("T", bound=Model)


class BaseRepository(ABC, Generic[T]):
    """Interfaz genérica para repositorios."""

    @abstractmethod
    def create(self, **data: Any) -> T:
        raise NotImplementedError

    @abstractmethod
    def update(self, instance: T, **data: Any) -> T:
        raise NotImplementedError

    @abstractmethod
    def get_by_id(self, object_id: Any) -> T:
        raise NotImplementedError

    @abstractmethod
    def delete(self, instance: T) -> None:
        raise NotImplementedError

    @abstractmethod
    def list(self) -> list[T]:
        raise NotImplementedError
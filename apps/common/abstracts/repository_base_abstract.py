from abc import ABC, abstractmethod
from typing import Generic, TypeVar, List

T = TypeVar("T")  # Tipo genérico para el modelo

class BaseRepository(ABC, Generic[T]):
    """Interfaz genérica para repositorios."""

    @abstractmethod
    def create(self, data: dict) -> T:
        pass

    @abstractmethod
    def update(self, instance: T, data: dict) -> T:
        pass

    @abstractmethod
    def get_by_id(self, id: int) -> T:
        pass

    @abstractmethod
    def delete(self, instance: T) -> None:
        pass
    
    @abstractmethod
    def list(self) -> List[T]:
        pass
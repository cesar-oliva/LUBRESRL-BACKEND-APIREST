# apps/common/repositories/django_repository.py
from django.db import models
from typing import Type
from .repository_base_abstract import BaseRepository, T

class DjangoRepository(BaseRepository[T]):
    """Implementación genérica de BaseRepository usando Django ORM."""

    def __init__(self, model: Type[models.Model]):
        self.model = model

    def create(self, **data: dict) -> T:
        instance = self.model(**data)
        instance.full_clean()  # Validación de Django (campos obligatorios, formatos, etc)
        instance.save()
        return instance

    def update(self, instance: T, **data: dict) -> T:
        for attr, value in data.items():
            setattr(instance, attr, value)
        instance.full_clean()
        instance.save()
        return instance

    def get_by_id(self, id: int) -> T:
        return self.model.objects.get(pk=id)

    def delete(self, instance: T) -> None:
        instance.delete()

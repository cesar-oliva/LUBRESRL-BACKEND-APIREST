from typing import Any, Type

from django.db import models
from django.db.models import QuerySet

from .repository_base_abstract import BaseRepository, T


class DjangoRepository(BaseRepository[T]):
    """Implementación ORM ligada a un alias explícito de base de datos."""

    def __init__(self, model: Type[T], db_alias: str) -> None:
        self.model = model
        self.db_alias = db_alias

    def create(self, **data: Any) -> T:
        instance = self.model(**data)
        instance.full_clean()
        instance.save(using=self.db_alias)
        return instance

    def update(self, instance: T, **data: Any) -> T:
        for attr, value in data.items():
            setattr(instance, attr, value)
        instance.full_clean()
        instance.save(using=self.db_alias)
        return instance

    def get_by_id(self, object_id: Any) -> T:
        return self.queryset().get(pk=object_id)

    def delete(self, instance: T) -> None:
        active_field = self.model._meta.get_field("is_active")
        setattr(instance, active_field.attname, False)
        instance.save(
            using=self.db_alias,
            update_fields=[active_field.name],
        )

    def queryset(self) -> QuerySet[T]:
        return self.model.objects.using(self.db_alias).all()

    def list(self) -> list[T]:
        return list(self.queryset())
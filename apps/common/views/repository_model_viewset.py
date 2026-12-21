from typing import Any

from django.db.models import Model, QuerySet

from apps.common.services.django_model_service import DjangoModelService


class RepositoryModelViewSetMixin:
    def get_service(self) -> DjangoModelService[Any]:
        raise NotImplementedError

    def get_queryset(self) -> QuerySet[Model]:
        return self.get_service().queryset()

    def perform_create(self, serializer: Any) -> None:
        serializer.instance = self.get_service().create(
            **serializer.validated_data
        )

    def perform_update(self, serializer: Any) -> None:
        serializer.instance = self.get_service().update(
            serializer.instance, **serializer.validated_data
        )

    def perform_destroy(self, instance: Model) -> None:
        self.get_service().delete(instance)

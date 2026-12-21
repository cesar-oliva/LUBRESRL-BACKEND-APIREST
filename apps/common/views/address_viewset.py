from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from apps.common.models.address_model import Address
from apps.common.repositories.address_repository import AddressRepository
from apps.common.serializers.address_serializer import AddressSerializer
from apps.common.services.address_service import AddressService
from apps.common.views.repository_model_viewset import (
    RepositoryModelViewSetMixin,
)
from apps.tenant.utils.tenant_context_util import getCurrentTenant


class AddressViewSet(RepositoryModelViewSetMixin, viewsets.ModelViewSet):
    permission_classes = [IsAuthenticatedOrReadOnly]
    queryset = Address.objects.all()
    serializer_class = AddressSerializer

    def get_service(self) -> AddressService:
        repository = AddressRepository(db_alias=getCurrentTenant())
        return AddressService(repository)

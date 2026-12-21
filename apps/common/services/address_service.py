from apps.common.repositories.address_repository import AddressRepository
from apps.common.services.django_model_service import DjangoModelService
from apps.common.models.address_model import Address


class AddressService(DjangoModelService[Address]):
    def __init__(self, repository: AddressRepository) -> None:
        super().__init__(repository)

    def create_address(self, validated_data: dict) -> Address:
        return self.repository.create(**validated_data)
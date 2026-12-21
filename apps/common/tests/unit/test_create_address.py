import logging
from unittest.mock import MagicMock
from apps.common.repositories.address_repository import AddressRepository
from apps.common.services.address_service import AddressService
from apps.common.tests.factories.address_factory import AddressFactory


logger = logging.getLogger(__name__)

def test_create_address_with_data_valid():
    repository = MagicMock(spec=AddressRepository)
    service = AddressService(repository)

    address_instance = AddressFactory.build()
    validated_data = {
        "street": address_instance.street,
        "street_type": address_instance.street_type,
        "town": address_instance.town,
        "number": address_instance.number,
        "floor": address_instance.floor,
        "apartment": address_instance.apartment,
        "neighborhood": address_instance.neighborhood,
        "block": address_instance.block,
        "lot": address_instance.lot,
        "house": address_instance.house,
        "additional_reference": address_instance.additional_reference,
    }
    
    logger.info(f"Validated data: {validated_data}")

    created_address = MagicMock()
    repository.create.return_value = created_address
    result = service.create_address(validated_data)
    repository.create.assert_called_once_with(**validated_data)
    assert result == created_address
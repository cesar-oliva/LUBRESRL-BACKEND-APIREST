from apps.common.repositories.address_repository import AddressRepository

class AddressService:
    def __init__(self):
        self.repo = AddressRepository()

    def create_address(self, validated_data):
        address= self.repo.create(**validated_data)
        return address
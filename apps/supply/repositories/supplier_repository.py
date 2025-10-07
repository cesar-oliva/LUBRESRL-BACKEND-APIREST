from apps.supply.models import Supplier
from apps.common.abstracts.repository_django_base_abstract import DjangoRepository
from apps.common.repositories.address_repository import AddressRepository
from apps.supply.repositories.supplier_address_repository import SupplierAddressRepository
from apps.supply.repositories.supplier_regimen_repository import SupplierRegimenRepository

class SupplierRepository(DjangoRepository[Supplier]):
    def __init__(self):
        super().__init__(Supplier)
    
    def get_by_id(self, document_number: str) -> Supplier:
        return self.model.objects.get(document_number=document_number)
    
    def exists_by_document_number(document_number: str) -> bool:
        return Supplier.objects.filter(document_number=document_number).exists()
    
    def add_regimen(self, supplier: Supplier, regimen_code: str):
        return SupplierRegimenRepository.create(income_tax_regimen_id=regimen_code)
    
    def add_address(
        self,
        supplier: Supplier,
        address_data: dict,
        address_type: str = "FI",  # Default 'Fiscal'
        is_primary: bool = False
    ):
        # 1. Crear Address
        address = AddressRepository.create(**address_data)
        
        # 2. Asociarla al Supplier
        return SupplierAddressRepository.create(
            supplier=supplier,
            address=address,
            address_type=address_type,
            is_primary=is_primary
        )

    def clear_regimens(self, supplier: Supplier):
        supplier.supplier_regimens.all().delete()
    

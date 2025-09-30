from apps.supply.models import Supplier
from apps.common.abstracts.repository_django_base_abstract import DjangoRepository

class SupplierRepository(DjangoRepository[Supplier]):
    def __init__(self):
        super().__init__(Supplier)
    
    def get_by_id(self, document_number: str) -> Supplier:
        return self.model.objects.get(document_number=document_number)
    
    def add_regimen(self, supplier: Supplier, regimen_code: str):
        return supplier.supplier_regimens.create(income_tax_regimen_id=regimen_code)
    
    def add_address(
        self,
        supplier: Supplier,
        address_data: dict,
        address_type: str = "FI",  # Default 'Fiscal'
        is_primary: bool = False
    ):
        # 1. Crear Address
        address = Address.objects.create(**address_data)

        # 2. Asociarla al Supplier
        return SupplierAddress.objects.create(
            supplier=supplier,
            address=address,
            address_type=address_type,
            is_primary=is_primary
        )

    def clear_regimens(self, supplier: Supplier):
        supplier.supplier_regimens.all().delete()
    

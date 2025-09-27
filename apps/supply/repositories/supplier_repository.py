from apps.supply.models import Supplier
from apps.common.abstracts.repository_django_base_abstract import DjangoRepository

class SupplierRepository(DjangoRepository[Supplier]):
    def __init__(self):
        super().__init__(Supplier)
    
    def get_by_id(self, document_number: str) -> Supplier:
        return self.model.objects.get(document_number=document_number)
    
    def add_regimen(self, supplier: Supplier, regimen_code: str):
        return supplier.supplierregimen_set.create(income_tax_regimen_id=regimen_code)

    def clear_regimens(self, supplier: Supplier):
        supplier.supplierregimen_set.all().delete()
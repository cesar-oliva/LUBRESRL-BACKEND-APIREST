from apps.supply.models import SupplierRegimen
from apps.common.repositories.django_repository import DjangoRepository

class SupplierRegimenRepository(DjangoRepository[SupplierRegimen]): 
    def __init__(self):
        super().__init__(SupplierRegimen)

    def add(self, supplier, regimen_code):
        return supplier.supplierregimen_set.create(income_tax_regimen_id=regimen_code)

    def clear(self, supplier):
        supplier.supplierregimen_set.all().delete()
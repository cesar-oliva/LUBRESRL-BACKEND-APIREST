from apps.supply.models import SupplierAddress
from apps.common.abstracts.repository_django_base_abstract import DjangoRepository

class SupplierAddressRepository(DjangoRepository[SupplierAddress]):
    def __init__(self):
        super().__init__(SupplierAddress)
    
   
    

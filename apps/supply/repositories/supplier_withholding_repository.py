from apps.supply.models import SupplierWithholding
from apps.common.abstracts.repository_django_base_abstract import DjangoRepository

class SupplierWithholdingRepository(DjangoRepository[SupplierWithholding]): 
    def __init__(self):
        super().__init__(SupplierWithholding)


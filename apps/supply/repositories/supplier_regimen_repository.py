from apps.supply.models import SupplierRegimen
from apps.common.abstracts.repository_django_base_abstract import DjangoRepository

class SupplierRegimenRepository(DjangoRepository[SupplierRegimen]): 
    def __init__(self):
        super().__init__(SupplierRegimen)


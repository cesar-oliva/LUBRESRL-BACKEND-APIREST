from apps.common.models import Address
from apps.common.abstracts.repository_django_base_abstract import DjangoRepository

class AddressRepository(DjangoRepository[Address]):
    def __init__(self):
        super().__init__(Address)
    

    

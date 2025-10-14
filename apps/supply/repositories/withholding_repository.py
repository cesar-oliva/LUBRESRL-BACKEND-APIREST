from apps.supply.models import Withholding
from apps.common.abstracts.repository_django_base_abstract import DjangoRepository


class WithholdingRepository(DjangoRepository[Withholding]):
    def __init__(self):
        super().__init__(Withholding)



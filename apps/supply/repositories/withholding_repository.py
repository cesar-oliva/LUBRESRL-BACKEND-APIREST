from apps.supply.models import Withholding, SupplierWithholding
from apps.common.repositories.django_repository import DjangoRepository


class WithholdingRepository(DjangoRepository[Withholding]):
    def __init__(self):
        super().__init__(Withholding)


    def upsert_supplier_withholding(self, supplier, withholding, regimen, defaults):
        return SupplierWithholding.objects.update_or_create(
            supplier=supplier,
            withholding=withholding,
            income_tax_regimen=regimen,
            defaults=defaults,
        )

from apps.supply.models import IncomeTax, IncomeTaxRegimen
from apps.common.abstracts.repository_django_base_abstract import DjangoRepository

class IncomeTaxRepository(DjangoRepository[IncomeTax]):
    def __init__(self):
        super().__init__(IncomeTax)
    
    def get_by_regimen_and_condition(self, regimen_code, tax_condition):
        return IncomeTax.objects.filter(
            code_regimen=regimen_code,
            tax_condition=tax_condition
        ).first()

    def get_regimen_by_id(self, pk):
        return IncomeTaxRegimen.objects.get(pk=pk)
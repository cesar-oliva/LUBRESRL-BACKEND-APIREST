import factory
from apps.supply.models.income_tax_regimen_model import IncomeTaxRegimen
from apps.supply.tests.factories.withholding_factory import WithholdingFactory

class IncomeTaxRegimenFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = IncomeTaxRegimen
    
    withholding = factory.SubFactory(WithholdingFactory)
    resolution = factory.Faker('numerify', text='####') 
    code_regimen = factory.Iterator([
        99, 95, 94, 86, 83, 82, 81, 80,
        78, 691, 56, 55, 531, 53, 51, 46
    ])
    description = factory.Faker('word')
 
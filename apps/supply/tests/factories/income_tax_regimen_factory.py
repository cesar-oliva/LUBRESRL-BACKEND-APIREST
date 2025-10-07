import factory
from apps.supply.models.income_tax_regimen_model import IncomeTaxRegimen

class IncomeTaxRegimenFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = IncomeTaxRegimen
    
    name = factory.Faker('word')
    description = factory.Faker('sentence')
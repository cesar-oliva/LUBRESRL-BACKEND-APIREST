import factory
from apps.supply.models.withholding_model import Withholding

class WithholdingFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Withholding
    
    name = factory.Faker('word')
    description = factory.Faker('sentence')
import factory
import random
from apps.supply.models.withholding_model import Withholding

class WithholdingFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Withholding
    
    tax_code = factory.Iterator([217, 914])
    name = factory.Faker('word')
    default_tax_rate = factory.LazyFunction(lambda: round(random.uniform(0, 100), 2))
    
    
  
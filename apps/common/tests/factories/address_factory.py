import factory
import random
from faker import Faker
from apps.common.models.address_model import Address
from apps.common.enums.street_type_choice_enum import StreetTypeChoice
from apps.common.tests.factories.town_factory import TownFactory

fake = Faker()

def fake_street_type():
    return random.choice([choice.value for choice in StreetTypeChoice])

class AddressFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Address
    
    street = factory.Faker("street_name")
    street_type  = factory.LazyFunction(fake_street_type)
    town = factory.SubFactory(TownFactory)
    number = factory.Faker("building_number")
    floor = factory.Faker("random_digit_not_null")
    apartment = factory.Faker("bothify", text="Depto ##")
    neighborhood = factory.Faker("city_suffix")
    block = factory.Faker("bothify", text="Mzna ##")
    lot = factory.Faker("bothify", text="Lote ##")
    house = factory.Faker("bothify", text="Casa ##")
    additional_reference = factory.Faker("sentence", nb_words=6)
  
   
    



import factory
from apps.common.models.address_model import Address
from apps.common.enums.street_type_choice_enum import StreetTypeChoice
from apps.common.tests.factories.town_factory import TownFactory

class AddressFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Address
    
    street = factory.Faker("street_name")
    street_type  = factory.Iterator([choice[0] for choice in StreetTypeChoice.choices])
    town = factory.SubFactory(TownFactory)
    number = factory.Faker("building_number")
    floor = factory.Faker("random_digit_not_null")
    apartment = factory.Faker("bothify", text="Depto ##")
    neighborhood = factory.Faker("city_suffix")
    block = factory.Faker("bothify", text="Mzna ##")
    lot = factory.Faker("bothify", text="Lote ##")
    house = factory.Faker("bothify", text="Casa ##")
    additional_reference = factory.Faker("sentence", nb_words=6)
  
   
    



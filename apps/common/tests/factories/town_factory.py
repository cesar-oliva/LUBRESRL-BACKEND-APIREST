import factory
from apps.common.models.town_model import Town
from apps.common.models.city_model import City
from apps.common.models.state_model import State
from apps.common.models.country_model import Country


class CountryFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Country

    name = factory.Faker("country")
    full_name = factory.LazyAttribute(lambda o: f"República de {o.name}")
    iso_alpha_2 = factory.Faker("country_code")
    iso_alpha_3 = factory.Faker("country_code")
    iso_numeric = factory.Faker("numerify", text="###")


class StateFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = State

    country = factory.SubFactory(CountryFactory)
    name = factory.Faker("state")
    full_name = factory.LazyAttribute(lambda o: f"Provincia de {o.name}")
    iso_alpha_2 = factory.Faker("bothify", text="??")
    iso_numeric = factory.Faker("numerify", text="##")


class CityFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = City

    state = factory.SubFactory(StateFactory)
    name = factory.Faker("city")
    full_name = factory.LazyAttribute(lambda o: f"Ciudad de {o.name}")
    iso_alpha_2 = factory.Faker("bothify", text="??")
    category = "DP"  # o CityCategoryChoice.DEPARTMENT si está importado


class TownFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Town

    city = factory.SubFactory(CityFactory)
    code = factory.Faker("postcode")
    name = factory.Faker("city_suffix")  # o "city" si querés localidades completas

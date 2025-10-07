import pytest
from faker import Faker
import random
from apps.common.enums.address_type_choice_enum import AddressTypeChoice
from apps.common.enums.street_type_choice_enum import StreetTypeChoice
from apps.common.tests.integration.utils.town_data import town_data as generate_town_data

fake = Faker()


def fake_address_type():
    return random.choice([choice.value for choice in AddressTypeChoice])

def fake_street_type():
    return random.choice([choice.value for choice in StreetTypeChoice])

@pytest.fixture
def town_data():
    return generate_town_data() 

def address_data(town_data):
    return [{
        "street": fake.street_name(),
        "street_type": random.choice([choice.value for choice in StreetTypeChoice]),
        "town": town_data,
        "number": fake.building_number(),
        "floor": str(fake.random_int(min=0, max=20)),
        "apartment": fake.bothify(text='??##'),
        "neighborhood": fake.word().title(),
        "block": fake.bothify(text='B#'),
        "lot": str(fake.random_int(min=1, max=99)),
        "house": str(fake.random_int(min=1, max=999)),
        "additional_reference": fake.sentence(nb_words=6),
    }]
from faker import Faker
import random
from apps.common.enums.city_category_choice_enum import CityCategoryChoice


fake = Faker()

def city_data(state_data):
    return {
        "id": fake.random_int(min=1, max=99),
        "name": fake.name(),
        "full_name": fake.name(),
        "iso_alpha_2": fake.country_code(representation="alpha-2"),
        "category": random.choice([choice.value for choice in CityCategoryChoice]),
        "state": state_data,
    }
    



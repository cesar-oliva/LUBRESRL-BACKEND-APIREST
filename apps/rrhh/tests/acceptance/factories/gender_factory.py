import factory
from faker import Faker
import re
from datetime import date
from factory.django import DjangoModelFactory
from apps.common.models.gender_model import Gender

faker = Faker()


def get_unique_gender(description="Masculino"):
    gender = Gender.objects.filter(description=description).first()
    if not gender:
        gender = Gender.objects.create(description=description)
    return gender


class GenderFactory(DjangoModelFactory):
    class Meta:
        model = Gender

    description = factory.LazyFunction(lambda: get_unique_gender().description)

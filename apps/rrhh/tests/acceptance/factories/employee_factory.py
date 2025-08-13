import factory
from faker import Faker
import re
from datetime import date
from factory.django import DjangoModelFactory
from apps.rrhh.models.employee_model import Employee
from apps.rrhh.tests.acceptance.factories.gender_factory import (
    get_unique_gender,
)

faker = Faker()


class EmployeeFactory(DjangoModelFactory):
    class Meta:
        model = Employee

    cuil = factory.Faker("random_number", digits=11)
    first_name = faker.name()
    last_name = faker.name()
    dni = factory.Faker("random_number", digits=8)
    phone = factory.LazyAttribute(
        lambda obj: re.sub(r"\D", "", faker.phone_number())[:10]
    )
    email = factory.Faker("company_email")
    birth_date = factory.LazyFunction(date.today)
    gender = factory.LazyFunction(get_unique_gender)

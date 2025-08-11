import factory
import uuid
from faker import Faker
import re
from factory.django import DjangoModelFactory
from apps.rrhh.models.social_security_model import SocialSecurity

faker = Faker()


class SocialSecurityFactory(DjangoModelFactory):
    class Meta:
        model = SocialSecurity

    code = factory.LazyFunction(lambda: f"C{uuid.uuid4().hex[:4].upper()}")
    description = factory.Faker("word")
    acronym = factory.Faker("lexify", text="????")
    phone = factory.LazyAttribute(
        lambda obj: re.sub(r"\D", "", faker.phone_number())[:10]
    )
    email = factory.Faker("company_email")

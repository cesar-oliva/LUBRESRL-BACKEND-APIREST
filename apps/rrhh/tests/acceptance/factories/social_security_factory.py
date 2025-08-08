import factory
from faker import Faker
import re
from factory.django import DjangoModelFactory
from apps.rrhh.models.social_security_model import  SocialSecurity

faker = Faker()

class SocialSecurityFactory(DjangoModelFactory):
    class Meta:
        model = SocialSecurity

    code = factory.Sequence(lambda n: f"CT{n:03d}")
    description = factory.Faker('word')
    acronym = factory.Faker('lexify', text='????') 
    phone = factory.LazyAttribute(lambda obj: re.sub(r'\D', '', faker.phone_number())[:10])
    email = factory.Faker('company_email')


import factory
import uuid
from factory.django import DjangoModelFactory
from apps.rrhh.models.employment_agreement_model import  EmploymentAgreement

class EmploymentAgreementFactory(DjangoModelFactory):
    class Meta:
        model = EmploymentAgreement

    code = factory.LazyFunction(lambda: f"C{uuid.uuid4().hex[:4].upper()}")
    description = factory.Faker('word')


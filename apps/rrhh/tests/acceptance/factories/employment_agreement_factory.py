import factory
from factory.django import DjangoModelFactory
from apps.rrhh.models.employment_agreement_model import  EmploymentAgreement

class EmploymentAgreementFactory(DjangoModelFactory):
    class Meta:
        model = EmploymentAgreement

    code = factory.Faker('bothify', text='CT-##')
    description = factory.Faker('word')


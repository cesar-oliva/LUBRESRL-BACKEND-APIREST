import factory
from factory.django import DjangoModelFactory
from apps.rrhh.models.type_of_contract_model import  TypeOfContract

class TypeOfContractFactory(DjangoModelFactory):
    class Meta:
        model = TypeOfContract

    code = factory.Faker('bothify', text='CT-##')
    description = factory.Faker('word')

import factory
import uuid
from factory.django import DjangoModelFactory
from apps.rrhh.models.type_of_contract_model import TypeOfContract


class TypeOfContractFactory(DjangoModelFactory):
    class Meta:
        model = TypeOfContract

    code = factory.LazyFunction(lambda: f"C{uuid.uuid4().hex[:4].upper()}")

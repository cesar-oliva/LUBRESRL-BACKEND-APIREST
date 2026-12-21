import factory
import random
from faker import Faker
from apps.supply.models.supplier_model import Supplier
from apps.supply.enums.document_type_choice_enum import DocumentTypeChoice
from apps.supply.enums.tax_condition_choice_enum import TaxConditionChoice
from apps.supply.enums.suspended_subjects_choice_enum import SuspendedSubjectsChoice
from apps.supply.enums.tax_payer_choice_enum import TaxPayerChoice
from apps.common.tests.factories.address_factory import AddressFactory
from apps.supply.models.supplier_address_model import SupplierAddress

fake = Faker()

def fake_document_type() -> int:
    return int(random.choice([choice.value for choice in DocumentTypeChoice]))

def fake_tax_condition() -> int:
    return int(random.choice([choice.value for choice in TaxConditionChoice]))

def fake_tax_payer():
    return random.choice([choice.value for choice in TaxPayerChoice])

def fake_suspended_subjects() -> int:
    return random.choice([choice.value for choice in SuspendedSubjectsChoice])


class SupplierFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Supplier

    document_type = factory.LazyFunction(fake_document_type)
    document_number = factory.Faker('numerify', text='###########')
    tax_condition = factory.LazyFunction(fake_tax_condition)
    tax_payer = factory.LazyFunction(fake_tax_payer)
    name = factory.Faker('company')
    website = factory.LazyAttribute(lambda _: f"https://{fake.domain_name()}")
    phone = factory.Faker('numerify', text='##########')  
    email = factory.Faker('email')
    contact_person = factory.LazyAttribute(lambda _: f"{fake.first_name()} {fake.last_name()}")
    suspended_subjects = factory.LazyFunction(fake_suspended_subjects)

    @factory.post_generation
    def addresses(self, create, extracted, **kwargs):
        if not create:
            return

        if extracted:
            for address in extracted:
                SupplierAddress.objects.create(supplier=self, address=address)
        else:
            # Dirección por defecto
            address = AddressFactory.create()
            SupplierAddress.objects.create(supplier=self, address=address)


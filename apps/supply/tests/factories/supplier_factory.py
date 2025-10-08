import factory
import random
from faker import Faker
from apps.supply.models.supplier_model import Supplier
from apps.supply.enums.document_type_choice_enum import DocumentTypeChoice
from apps.supply.enums.tax_condition_choice_enum import TaxConditionChoice
from apps.supply.enums.suspended_subjects_choice_enum import SuspendedSubjectsChoice
from apps.supply.enums.taxpayer_type_choice_enum import TaxPayerTypeChoice
from apps.common.tests.factories.address_factory import AddressFactory
from apps.supply.tests.factories.withholding_factory import WithholdingFactory
from apps.supply.tests.factories.income_tax_regimen_factory import IncomeTaxRegimenFactory

fake = Faker()

def fake_document_type()-> int:
    return int(random.choice([choice.value for choice in DocumentTypeChoice]))

def fake_tax_condition()-> int:
    return int(random.choice([choice.value for choice in TaxConditionChoice]))

def fake_tax_payer():
    return random.choice([choice.value for choice in TaxPayerTypeChoice])

class SupplierFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Supplier

    document_type = factory.Iterator([choice[0] for choice in DocumentTypeChoice.choices])
    document_number = factory.Faker('ssn')
    tax_condition = factory.Iterator([choice[0] for choice in TaxConditionChoice.choices])
    tax_payer = factory.Iterator([choice[0] for choice in TaxPayerTypeChoice.choices])
    name = factory.Faker('company')
    website = factory.Faker('url')
    phone = factory.Faker('phone_number')
    email = factory.Faker('email')
    contact_person = factory.Faker('name')
    suspended_subjects = factory.Iterator([choice[0] for choice in SuspendedSubjectsChoice.choices])

    addresses = factory.RelatedFactoryList(
        AddressFactory,
        factory_related_name="supplier",
        size=2,  
    )
    
    # withholdings = factory.RelatedFactoryList(
    #     WithholdingFactory, 'supplier', size=1  # Similarly, you can adjust size
    # )
    
    # regimens = factory.RelatedFactoryList(
    #     IncomeTaxRegimenFactory, 'supplier', size=1
    # )

    @factory.post_generation
    def addresses(self, create, extracted, **kwargs):
        if extracted:
            for address in extracted:
                self.addresses.add(address)

    @factory.post_generation
    def withholdings(self, create, extracted, **kwargs):
        if extracted:
            for withholding in extracted:
                self.withholdings.add(withholding)
    
    @factory.post_generation
    def regimens(self, create, extracted, **kwargs):
        if extracted:
            for regimen in extracted:
                self.regimens.add(regimen)
    



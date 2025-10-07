import random
from faker import Faker
from apps.supply.enums.document_type_choice_enum import DocumentTypeChoice
from apps.supply.enums.tax_condition_choice_enum import TaxConditionChoice
from apps.supply.enums.taxpayer_type_choice_enum import TaxPayerTypeChoice
from apps.common.tests.integration.utils.address_data import address_data 

fake = Faker()

def fake_document_type()-> int:
    return int(random.choice([choice.value for choice in DocumentTypeChoice]))

def fake_tax_condition()-> int:
    return int(random.choice([choice.value for choice in TaxConditionChoice]))

def fake_tax_payer():
    return random.choice([choice.value for choice in TaxPayerTypeChoice])

def supplier_data(town_data):
    return {
        "document_type": fake_document_type(),
        "document_number": fake.numerify(text='###########'),
        "tax_condition": fake_tax_condition(),
        "tax_payer": fake_tax_payer(),
        "name": fake.company(),
        "website": 'http://'+fake.domain_name(),
        "phone": '381'+fake.numerify(text="#######"),
        "email": fake.email(),
        "contact_person": fake.first_name(),
        "suspended_subjects": False,
        "addresses": address_data(town_data),
    }
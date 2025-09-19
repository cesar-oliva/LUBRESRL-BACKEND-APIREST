import factory
from factory.django import DjangoModelFactory
from datetime import date
from apps.rrhh.models.contract_model import Contract
from apps.rrhh.tests.acceptance.factories.type_contract_factory import (
    TypeOfContractFactory,
)
from apps.rrhh.tests.acceptance.factories.social_security_factory import (
    SocialSecurityFactory,
)
from apps.rrhh.tests.acceptance.factories.employment_agreement_factory import (
    EmploymentAgreementFactory,
)
from apps.rrhh.tests.acceptance.factories.employee_factory import (
    EmployeeFactory,
)


class ContractFactory(DjangoModelFactory):
    class Meta:
        model = Contract

    employee = factory.SubFactory(EmployeeFactory)
    type_contract = factory.SubFactory(TypeOfContractFactory)
    employment_agreement = factory.SubFactory(EmploymentAgreementFactory)
    social_security = factory.SubFactory(SocialSecurityFactory)
    start_date = factory.LazyFunction(date.today)
    end_date = None
    is_active = True

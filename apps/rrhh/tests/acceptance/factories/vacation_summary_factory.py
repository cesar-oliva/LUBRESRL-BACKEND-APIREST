import factory
import random
from datetime import datetime
from factory.django import DjangoModelFactory
from apps.rrhh.models.vacation_summary_model import VacationSummary
from apps.rrhh.tests.acceptance.factories.contract_factory import (
    ContractFactory,
)


class VacationSummaryFactory(DjangoModelFactory):
    class Meta:
        model = VacationSummary

    period = factory.LazyFunction(
        lambda: random.randint(2000, datetime.now().year)
    )
    contract = factory.SubFactory(ContractFactory)
    total_vacation_days = factory.LazyFunction(
        lambda: random.choice([14, 21, 28, 35])
    )

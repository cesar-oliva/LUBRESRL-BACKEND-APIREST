import factory
from datetime import timedelta, date
import random
from apps.rrhh.tests.acceptance.factories.vacation_summary_factory import (
    VacationSummaryFactory,
)
from factory.django import DjangoModelFactory
from apps.rrhh.models.vacation_trip_model import VacationTrip


class VacationTripFactory(DjangoModelFactory):
    class Meta:
        model = VacationTrip

    vacation_summary = factory.SubFactory(VacationSummaryFactory)
    start_date = factory.LazyFunction(
        lambda: date.today() + timedelta(days=random.randint(1, 30))
    )
    end_date = factory.LazyAttribute(
        lambda o: o.start_date + timedelta(days=random.randint(1, 10))
    )
    state = factory.LazyFunction(lambda: random.choice(["AP", "RE", "CA"]))

from behave import given, when, then
from unittest.mock import patch
from datetime import datetime
from apps.rrhh.services.vacationSummaryService import VacationSummaryService

DATE_FORMAT = "%Y-%m-%d"


class DummyTrip:
    def __init__(self, start_date, end_date, state):
        self.start_date = start_date
        self.end_date = end_date
        self.state = state


class DummyVacationSummary:
    def __init__(self, total_vacation_days):
        self.total_vacation_days = total_vacation_days
        self.remaining_days = None


@given("un VacationSummary con {total_dias:d} días totales de vacaciones")
def step_impl_given_total_days(context, total_dias):
    context.vacation_summary = DummyVacationSummary(total_dias)


@given("viajes aprobados y pendientes con los siguientes viajes:")
def step_impl_given_trips_table(context):
    trips = []
    for row in context.table:
        start_date = (
            datetime.strptime(row["start_date"], DATE_FORMAT)
            if row["start_date"]
            else None
        )
        end_date = (
            datetime.strptime(row["end_date"], DATE_FORMAT) if row["end_date"] else None
        )
        state = row["state"]
        trips.append(DummyTrip(start_date, end_date, state))

    context.trips = [trip for trip in trips if trip.state in ("A", "R")]


@when("calculo los días restantes de vacaciones para cada uno")
def step_impl_when_calculate_remaining_days(context):
    with patch(
        "apps.rrhh.services.vacationSummaryService.VacationSummaryRepository.get_approved_and_pending_trips",
        return_value=context.trips,
    ):
        context.vacation_summary.remaining_days = (
            VacationSummaryService.calculate_remaining_days_value(
                context.vacation_summary
            )
        )


@then("el resultado debería ser {expected_days:g}")
def step_impl_then_check_remaining_days(context, expected_days):
    actual = round(context.vacation_summary.remaining_days, 1)
    expected = round(float(expected_days), 1)
    assert actual == expected, f"Esperado {expected} pero se obtuvo {actual}"

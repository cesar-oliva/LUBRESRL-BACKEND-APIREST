from apps.rrhh.models.vacation_summary_model import VacationSummary
from apps.tenant.utils.tenant_context_util import getCurrentTenant
from django.db.models import Q


class VacationSummaryRepository:

    @staticmethod
    def get_all():
        return VacationSummary.objects.using(getCurrentTenant()).all()

    @staticmethod
    def get_active_contracts():
        return VacationSummary.contract.objects.using(
            getCurrentTenant()
        ).filter(is_active=True)

    @staticmethod
    def update_or_create_summary(employee, period, total_days):
        return VacationSummary.objects.using(
            getCurrentTenant()
        ).update_or_create(
            employee=employee,
            period=period,
            defaults={"total_vacation_days": total_days},
        )

    @staticmethod
    def get_approved_trips(vacation_summary):
        return vacation_summary.trips.filter(state="AP")

    @staticmethod
    def get_requested_trips(vacation_summary):
        return vacation_summary.trips.filter(state="RE")

    @staticmethod
    def get_approved_and_pending_trips(vacation_summary):
        return vacation_summary.trips.filter(Q(state="AP") | Q(state="RE"))

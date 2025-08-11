from django.urls import path, include
from rest_framework import routers
from apps.rrhh.views.employee_view_set_view import EmployeeViewSet
from apps.rrhh.views.contract_view_set_view import ContractViewSet
from apps.rrhh.views.type_of_contract_view_set_view import (
    TypeOfContractViewSet,
)
from apps.rrhh.views.social_security_view_set_view import SocialSecurityViewSet
from apps.rrhh.views.employment_agreement_view_set_view import (
    EmploymentAgreementViewSet,
)
from apps.rrhh.views.vacation_trip_view_set_view import VacationTripViewSet
from apps.rrhh.views.vacation_summary_view_set_view import (
    VacationSummaryViewSet,
)
from apps.rrhh.views.dashboard_view_set_view import DashboardViewSet


router = routers.DefaultRouter()
router.register(r"employees", EmployeeViewSet, basename="employee")
router.register(r"contracts", ContractViewSet, basename="contract")
router.register(
    r"typeOfContracts", TypeOfContractViewSet, basename="type-of-contract"
)
router.register(
    r"socialSecuritys", SocialSecurityViewSet, basename="social-security"
)
router.register(
    r"employmentAgreements",
    EmploymentAgreementViewSet,
    basename="employment-agreement",
)
router.register(
    r"vacationTrips", VacationTripViewSet, basename="vacation-trip"
)
router.register(
    r"vacationSummary", VacationSummaryViewSet, basename="vacation-summary"
)
# router.register(r'Dashboards', DashboardViewSet, basename='dashboard')

urlpatterns = [path("", include(router.urls))]

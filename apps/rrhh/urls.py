from django.urls import path, include
from rest_framework import routers
from apps.rrhh.views.employeeViewSet import EmployeeViewSet
from apps.rrhh.views.contractViewSet import ContractViewSet
from apps.rrhh.views.typeOfContractViewSet import TypeOfContractViewSet
from apps.rrhh.views.socialSecurityViewSet import SocialSecurityViewSet
from apps.rrhh.views.employmentAgreementViewSet import EmploymentAgreementViewSet
from apps.rrhh.views.vacationTripViewSet import VacationTripViewSet
from apps.rrhh.views.vacationSummaryViewSet import VacationSummaryViewSet
from apps.rrhh.views.dashboardViewSet import DashboardViewSet



router = routers.DefaultRouter()
router.register(r'employees', EmployeeViewSet, basename='employee')
router.register(r'contracts', ContractViewSet, basename='contract')
router.register(r'typeOfContracts', TypeOfContractViewSet, basename='type-of-contract')
router.register(r'socialSecuritys', SocialSecurityViewSet, basename='social-security')
router.register(r'employmentAgreements', EmploymentAgreementViewSet, basename='employment-agreement')
router.register(r'vacationTrips', VacationTripViewSet, basename='vacation-trip')
router.register(r'vacationSummary', VacationSummaryViewSet, basename='vacation-summary')
# router.register(r'Dashboards', DashboardViewSet, basename='dashboard')

urlpatterns =[
    path('',include(router.urls))
]
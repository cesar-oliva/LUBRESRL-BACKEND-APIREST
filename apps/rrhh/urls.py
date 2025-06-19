from django.urls import path, include
from rest_framework import routers
from rrhh.views.employeeViewSet import EmployeeViewSet
from rrhh.views.contractViewSet import ContractViewSet
from rrhh.views.typeOfContractViewSet import TypeOfContractViewSet
from rrhh.views.socialSecurityViewSet import SocialSecurityViewSet
from rrhh.views.employmentAgreementViewSet import EmploymentAgreementViewSet
from rrhh.views.vacationTripViewSet import VacationTripViewSet
from rrhh.views.vacationSummaryViewSet import VacationSummaryViewSet
from rrhh.views.dashboardViewSet import DashboardViewSet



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
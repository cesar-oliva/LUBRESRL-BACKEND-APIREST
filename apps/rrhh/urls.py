from django.urls import path, include
from rest_framework import routers
from rrhh.views.employee import EmployeeViewSet
from rrhh.views.contract import ContractViewSet
from rrhh.views.typeOfContract import TypeOfContractViewSet
from rrhh.views.socialSecurity import SocialSecurityViewSet
from rrhh.views.employmentAgreement import EmploymentAgreementViewSet
from rrhh.views.vacationTrip import VacationTripViewSet
from rrhh.views.dashboard import DashboardViewSet



router = routers.DefaultRouter()
router.register(r'Employees',EmployeeViewSet)
router.register(r'Contracts',ContractViewSet)
router.register(r'TypeOfContracts',TypeOfContractViewSet)
router.register(r'SocialSecuritys',SocialSecurityViewSet)
router.register(r'EmploymentAgreements',EmploymentAgreementViewSet)
router.register(r'VacationTrips',VacationTripViewSet)
""" router.register(r'Dashboards', DashboardViewSet, basename='dashboard') """

urlpatterns =[
    path('',include(router.urls))
]
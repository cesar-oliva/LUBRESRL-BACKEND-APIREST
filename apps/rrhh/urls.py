from django.urls import path, include
from rest_framework import routers
from rrhh.views.employee import EmployeeViewSet
from rrhh.views.contract import ContractViewSet
from rrhh.views.type_of_contract import TypeOfContractViewSet
from rrhh.views.social_security import SocialSecurityViewSet
from rrhh.views.labor_agreement import LaborAgreementViewSet
from rrhh.views.vacation import VacationViewSet
from rrhh.views.vacation_trip import VacationTripViewSet
from rrhh.views.dashboard import DashboardViewSet



router = routers.DefaultRouter()
router.register(r'Employees',EmployeeViewSet)
router.register(r'Contracts',ContractViewSet)
router.register(r'TypeOfContracts',TypeOfContractViewSet)
router.register(r'SocialSecuritys',SocialSecurityViewSet)
router.register(r'LaborAgreements',LaborAgreementViewSet)
router.register(r'Vacations',VacationViewSet)
router.register(r'VacationTrips',VacationTripViewSet)
""" router.register(r'Dashboards', DashboardViewSet, basename='dashboard') """

urlpatterns =[
    path('',include(router.urls))
]
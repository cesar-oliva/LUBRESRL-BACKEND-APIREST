from django.urls import path, include
from rest_framework import routers
from rrhh.views.view_employee import EmployeeViewSet
from rrhh.views.view_gender import GenderViewSet
from rrhh.views.view_contract import ContractViewSet
from rrhh.views.view_address import AddressViewSet
from rrhh.views.view_departament import DepartamentViewSet
from rrhh.views.view_workstation import WorkstationViewSet
from rrhh.views.view_type_of_contract import TypeOfContractViewSet
from rrhh.views.view_business_unit import BusinessUnitViewSet
from rrhh.views.view_social_security import SocialSecurityViewSet
from rrhh.views.view_labor_agreement import LaborAgreementViewSet
from rrhh.views.view_vacation import VacationViewSet
from rrhh.views.view_vacation_trip import VacationTripViewSet

router = routers.DefaultRouter()
router.register(r'Employee',EmployeeViewSet)
router.register(r'Gender',GenderViewSet)
router.register(r'Contract',ContractViewSet)
router.register(r'Departament',DepartamentViewSet)
router.register(r'Workstation',WorkstationViewSet)
router.register(r'BusinessUnit',BusinessUnitViewSet)
router.register(r'Address',AddressViewSet)
router.register(r'TypeOfContract',TypeOfContractViewSet)
router.register(r'SocialSecurity',SocialSecurityViewSet)
router.register(r'LaborAgreement',LaborAgreementViewSet)
router.register(r'Vacation',VacationViewSet)
router.register(r'VacationTrip',VacationTripViewSet)

urlpatterns =[
    path('',include(router.urls))
]
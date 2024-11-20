from django.urls import path, include
from rest_framework import routers
from rrhh.view.view_employee import EmployeeViewSet
from rrhh.view.view_gender import GenderViewSet
from rrhh.view.view_contract import ContractViewSet
from rrhh.view.view_address import AddressViewSet
from rrhh.view.view_departament import DepartamentViewSet
from rrhh.view.view_workstation import WorkstationViewSet
from rrhh.view.view_type_of_contract import TypeOfContractViewSet
from rrhh.view.view_business_unit import BusinessUnitViewSet
from rrhh.view.view_social_security import SocialSecurityViewSet
from rrhh.view.view_labor_agreement import LaborAgreementViewSet
from rrhh.view.view_vacation import VacationViewSet
from rrhh.view.view_vacation_trip import VacationTripViewSet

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
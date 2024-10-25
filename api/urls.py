from django.urls import path, include
from rest_framework import routers
from api.view.employee import EmployeeViewSet
from api.view.gender import GenderViewSet
from api.view.contract import ContractViewSet
from api.view.address import AddressViewSet
from api.view.departament import DepartamentViewSet
from api.view.workstation import WorkstationViewSet
from api.view.type_contract import TypeContractViewSet
from api.view.business_unit import BusinessUnitViewSet
from api.view.social_security import SocialSecurityViewSet
from api.view.labor_agreement import LaborAgreementViewSet
from api.view.vacation import VacationViewSet
from api.view.vacation_trip import VacationTripViewSet

router = routers.DefaultRouter()
router.register(r'Employee',EmployeeViewSet)
router.register(r'Gender',GenderViewSet)
router.register(r'Contract',ContractViewSet)
router.register(r'Departament',DepartamentViewSet)
router.register(r'Workstation',WorkstationViewSet)
router.register(r'BusinessUnit',BusinessUnitViewSet)
router.register(r'Address',AddressViewSet)
router.register(r'TypeContract',TypeContractViewSet)
router.register(r'SocialSecurity',SocialSecurityViewSet)
router.register(r'LaborAgreement',LaborAgreementViewSet)
router.register(r'Vacation',VacationViewSet)
router.register(r'VacationTrip',VacationTripViewSet)

urlpatterns =[
    path('',include(router.urls))
]
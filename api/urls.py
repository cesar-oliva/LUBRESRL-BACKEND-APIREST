from django.urls import path, include
from rest_framework import routers
from api.view.viewEmployee import EmployeeViewSet
from api.view.viewGender import GenderViewSet
from api.view.viewContract import ContractViewSet
from api.view.viewAddress import AddressViewSet
from api.view.viewDepartament import DepartamentViewSet
from api.view.viewWorkstation import WorkstationViewSet
from api.view.viewTypeContract import TypeContractViewSet
from api.view.viewBusinessUnit import BusinessUnitViewSet
from api.view.viewSocialSecurity import SocialSecurityViewSet
from api.view.viewLaborAgreement import LaborAgreementViewSet
from api.view.viewVacation import VacationViewSet
from api.view.viewVacationTrip import VacationTripViewSet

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
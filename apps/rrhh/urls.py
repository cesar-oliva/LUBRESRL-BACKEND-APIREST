from django.urls import path, include
from rest_framework import routers
from rrhh.views.employee import EmployeeViewSet
from rrhh.views.contract import ContractViewSet
from rrhh.views.departament import DepartamentViewSet
from rrhh.views.workstation import WorkstationViewSet
from rrhh.views.type_of_contract import TypeOfContractViewSet
from rrhh.views.business_unit import BusinessUnitViewSet
from rrhh.views.social_security import SocialSecurityViewSet
from rrhh.views.labor_agreement import LaborAgreementViewSet
from rrhh.views.vacation import VacationViewSet
from rrhh.views.vacation_trip import VacationTripViewSet

router = routers.DefaultRouter()
router.register(r'Employee',EmployeeViewSet)
router.register(r'Contract',ContractViewSet)
router.register(r'Departament',DepartamentViewSet)
router.register(r'Workstation',WorkstationViewSet)
router.register(r'BusinessUnit',BusinessUnitViewSet)
router.register(r'TypeOfContract',TypeOfContractViewSet)
router.register(r'SocialSecurity',SocialSecurityViewSet)
router.register(r'LaborAgreement',LaborAgreementViewSet)
router.register(r'Vacation',VacationViewSet)
router.register(r'VacationTrip',VacationTripViewSet)

urlpatterns =[
    path('',include(router.urls))
]
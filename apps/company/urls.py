from django.urls import path, include
from rest_framework import routers
from company.views.departament import DepartamentViewSet
from company.views.workstation import WorkstationViewSet
from company.views.business_unit import BusinessUnitViewSet


router = routers.DefaultRouter()
router.register(r'Departament',DepartamentViewSet)
router.register(r'Workstation',WorkstationViewSet)
router.register(r'BusinessUnit',BusinessUnitViewSet)

urlpatterns =[
    path('',include(router.urls))
]
from django.urls import path, include
from rest_framework import routers
from company.views.department import DepartmentViewSet
from company.views.workstation import WorkstationViewSet
from company.views.businessUnit import BusinessUnitViewSet


router = routers.DefaultRouter()
router.register(r'department',DepartmentViewSet)
router.register(r'workstation',WorkstationViewSet)
router.register(r'businessUnit',BusinessUnitViewSet)

urlpatterns =[
    path('',include(router.urls))
]
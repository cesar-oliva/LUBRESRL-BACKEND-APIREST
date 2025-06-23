from django.urls import path, include
from rest_framework import routers
from apps.enterprise.views.department import DepartmentViewSet
from apps.enterprise.views.workstation import WorkstationViewSet
from apps.enterprise.views.workstationRotation import WorkstationRotationViewSet
from apps.enterprise.views.businessUnit import BusinessUnitViewSet


router = routers.DefaultRouter()
router.register(r'department',DepartmentViewSet)
router.register(r'workstation',WorkstationViewSet)
router.register(r'businessUnit',BusinessUnitViewSet)
router.register(r'workstationRotation',WorkstationRotationViewSet)

urlpatterns =[
    path('',include(router.urls))
]
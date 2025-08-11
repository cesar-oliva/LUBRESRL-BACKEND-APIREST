from django.urls import path, include
from rest_framework import routers
from apps.enterprise.views.department_view import DepartmentViewSet
from apps.enterprise.views.workstation_view import WorkstationViewSet
from apps.enterprise.views.workstation_rotation_view import (
    WorkstationRotationViewSet,
)
from apps.enterprise.views.business_unit_view import BusinessUnitViewSet

# from apps.enterprise.views.vehicle_view import VehicleViewSet


router = routers.DefaultRouter()
router.register(r"department", DepartmentViewSet)
router.register(r"workstation", WorkstationViewSet)
router.register(r"businessUnit", BusinessUnitViewSet)
router.register(r"workstationRotation", WorkstationRotationViewSet)
# router.register(r'vehicle',VehicleViewSet)

urlpatterns = [path("", include(router.urls))]

from django.urls import path, include
from rest_framework import routers
from apps.delivery.views.vehicle_view import VehicleViewSet


router = routers.DefaultRouter()
router.register(r'vehicle',VehicleViewSet)

urlpatterns =[
    path('',include(router.urls))
]
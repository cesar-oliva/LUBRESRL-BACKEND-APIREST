from django.urls import path, include
from common.views.gender import GenderViewSet
from common.views.address import AddressViewSet
from rest_framework import routers

router = routers.DefaultRouter()
router.register(r'Gender',GenderViewSet)
router.register(r'Address',AddressViewSet)

urlpatterns =[
    path('',include(router.urls))
]
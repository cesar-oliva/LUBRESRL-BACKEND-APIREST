from django.urls import path, include
from rest_framework import routers
from apps.common.views.gender_viewset import GenderViewSet
from apps.common.views.address_viewset import AddressViewSet
from apps.common.views.town_list_viewset import TownViewSet
from apps.common.views.street_choice_viewset import StreetChoicesViewSet
from apps.common.views.address_choice_viewset import AddressChoicesViewSet

router = routers.DefaultRouter()
router.register(r"gender", GenderViewSet, basename='gender')
router.register(r"address", AddressViewSet, basename='address')
router.register(r"towns", TownViewSet, basename='town')
router.register(r'street-options', StreetChoicesViewSet, basename='street-choices')
router.register(r'address-options', AddressChoicesViewSet, basename='address-choices')

urlpatterns = [
    path("", include(router.urls)),
]

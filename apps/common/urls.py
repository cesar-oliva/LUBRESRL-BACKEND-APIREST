from django.urls import path, include
from apps.common.views.gender_view import GenderViewSet
from apps.common.views.address_view import AddressViewSet
from rest_framework import routers
from apps.common.views.swagger_view import schema_view
from apps.common.views.town_list_view import TownViewSet
from apps.common.views.street_choice_views import StreetChoicesViewSet
from apps.common.views.address_choice_views import AddressChoicesViewSet

router = routers.DefaultRouter()
router.register(r"gender", GenderViewSet, basename='gender')
router.register(r"address", AddressViewSet, basename='address')
router.register(r"towns", TownViewSet, basename='town')
router.register(r'street-options', StreetChoicesViewSet, basename='street-choices')
router.register(r'address-options', AddressChoicesViewSet, basename='address-choices')

urlpatterns = [
    path("", include(router.urls)),
    path(
        "swagger/",
        schema_view.with_ui("swagger", cache_timeout=0),
        name="schema-swagger-ui",
    ),
]

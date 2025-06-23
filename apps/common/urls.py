from django.urls import path, include
from apps.common.views.gender import GenderViewSet
from apps.common.views.address import AddressViewSet
from rest_framework import routers
from apps.common.views.swagger import schema_view

router = routers.DefaultRouter()
router.register(r'gender',GenderViewSet)
router.register(r'address',AddressViewSet)

urlpatterns =[
    path('',include(router.urls)),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
]
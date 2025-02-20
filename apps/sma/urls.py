from django.urls import path, include
from rest_framework import routers
from sma.views import risk



router = routers.DefaultRouter()
router.register(r'risk',risk.RiskViewSet)


urlpatterns =[
    path('',include(router.urls))
]
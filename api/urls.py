from django.urls import path, include
from rest_framework import routers
from api.view.viewEmployee import EmployeeViewSet
from api.view.viewGender import GenderViewSet
from api.view.viewContract import ContractViewSet

router = routers.DefaultRouter()
router.register(r'Employee',EmployeeViewSet)
router.register(r'Gender',GenderViewSet)
router.register(r'Contract',ContractViewSet)

urlpatterns =[
    path('',include(router.urls))
]
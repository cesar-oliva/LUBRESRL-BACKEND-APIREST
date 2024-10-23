from django.urls import path, include
from rest_framework import routers
from api.view.viewEmployee import EmployeeViewSet
from api.view.viewGender import GenderViewSet


router = routers.DefaultRouter()
router.register(r'Employee',EmployeeViewSet)
router.register(r'Gender',GenderViewSet)

urlpatterns =[
    path('',include(router.urls))
]
from django.urls import path, include
from rest_framework import routers


router = routers.DefaultRouter()
# router.register(r"requirement", EmployeeViewSet, basename="requirement")

# router.register(r'Dashboards', DashboardViewSet, basename='dashboard')

urlpatterns = [path("", include(router.urls))]

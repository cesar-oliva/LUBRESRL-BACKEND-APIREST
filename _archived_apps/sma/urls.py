from django.urls import path, include
from rest_framework import routers
from apps.sma.views.risk_assessment_view import RiskAssessmentViewSet

router = routers.DefaultRouter()
router.register(
    r"risk-assessments", RiskAssessmentViewSet, basename="risk-assessment"
)

urlpatterns = [
    path("", include(router.urls)),
]

from django.urls import path, include
from rest_framework import routers
from apps.sma.views.risk_assessment_view import RiskAssessmentViewSet
from apps.sma.views.requirement_evaluation_view import RequirementEvaluationViewSet

router = routers.DefaultRouter()
router.register(r'risk-assessments', RiskAssessmentViewSet, basename='risk-assessment')
router.register(r'evaluations', RequirementEvaluationViewSet, basename='requirement-evaluation')

urlpatterns = [
    path('', include(router.urls)),
]
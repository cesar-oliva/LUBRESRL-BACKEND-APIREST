from django.urls import include, path
from rest_framework import routers

from apps.quality.views.non_conformity_view import (
    CorrectiveActionViewSet,
    EffectivenessVerificationViewSet,
    FindingTypeViewSet,
    NonConformityViewSet,
    QualityKPIViewSet,
)

router = routers.DefaultRouter()
router.register(r"finding-types", FindingTypeViewSet, basename="quality-finding-type")
router.register(r"non-conformities", NonConformityViewSet, basename="quality-non-conformity")
router.register(r"actions", CorrectiveActionViewSet, basename="quality-action")
router.register(
    r"effectiveness-verifications",
    EffectivenessVerificationViewSet,
    basename="quality-effectiveness-verification",
)
router.register(r"kpis", QualityKPIViewSet, basename="quality-kpi")

urlpatterns = [path("", include(router.urls))]


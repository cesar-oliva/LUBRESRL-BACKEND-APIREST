from rest_framework import viewsets
from apps.common.models.gender_model import Gender
from apps.common.serializers.gender_serializer import GenderSerializer
from apps.common.services.common_model_service import CommonModelService
from apps.common.views.repository_model_viewset import (
    RepositoryModelViewSetMixin,
)
from apps.tenant.utils.tenant_context_util import getCurrentTenant


# Create your views here.
class GenderViewSet(RepositoryModelViewSetMixin, viewsets.ModelViewSet):
    queryset = Gender.objects.all()
    serializer_class = GenderSerializer

    def get_service(self) -> CommonModelService[Gender]:
        return CommonModelService(Gender, getCurrentTenant())

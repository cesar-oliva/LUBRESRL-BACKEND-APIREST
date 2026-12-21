from rest_framework import viewsets
from apps.enterprise.models.workstation_model import Workstation
from apps.enterprise.serializers.workstation_serializer import (
    WorkstationSerializer,
)
from apps.common.views.repository_model_viewset import (
    RepositoryModelViewSetMixin,
)
from apps.enterprise.services.enterprise_model_service import (
    EnterpriseModelService,
)
from apps.tenant.utils.tenant_context_util import getCurrentTenant

# Create your views here.
class WorkstationViewSet(RepositoryModelViewSetMixin, viewsets.ModelViewSet):
    queryset = Workstation.objects.all()
    serializer_class = WorkstationSerializer

    def get_service(self) -> EnterpriseModelService[Workstation]:
        return EnterpriseModelService(Workstation, getCurrentTenant())

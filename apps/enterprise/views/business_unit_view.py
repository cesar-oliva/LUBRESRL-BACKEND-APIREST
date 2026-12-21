from rest_framework import viewsets
from apps.enterprise.models.business_unit_model import BusinessUnit
from apps.enterprise.serializers.business_unit_serializer import (
    BusinessUnitSerializer,
)
from apps.common.views.repository_model_viewset import (
    RepositoryModelViewSetMixin,
)
from apps.enterprise.services.enterprise_model_service import (
    EnterpriseModelService,
)
from apps.tenant.utils.tenant_context_util import getCurrentTenant

# Create your views here.
class BusinessUnitViewSet(RepositoryModelViewSetMixin, viewsets.ModelViewSet):
    queryset = BusinessUnit.objects.all()
    serializer_class = BusinessUnitSerializer

    def get_service(self) -> EnterpriseModelService[BusinessUnit]:
        return EnterpriseModelService(BusinessUnit, getCurrentTenant())

from rest_framework import viewsets
from apps.enterprise.models.department_model import Department
from apps.enterprise.serializers.department_serializer import (
    DepartmentSerializer,
)
from apps.common.views.repository_model_viewset import (
    RepositoryModelViewSetMixin,
)
from apps.enterprise.services.enterprise_model_service import (
    EnterpriseModelService,
)
from apps.tenant.utils.tenant_context_util import getCurrentTenant

# Create your views here.
class DepartmentViewSet(RepositoryModelViewSetMixin, viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer

    def get_service(self) -> EnterpriseModelService[Department]:
        return EnterpriseModelService(Department, getCurrentTenant())

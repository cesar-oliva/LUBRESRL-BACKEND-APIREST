from django.db.models import QuerySet

from apps.common.services.django_model_service import DjangoModelService
from apps.tenant.models.tenant_model import Tenant
from apps.tenant.repositories.tenant_repository import TenantRepository


class TenantService(DjangoModelService[Tenant]):
    def __init__(self, repository: TenantRepository) -> None:
        super().__init__(repository)
        self.tenant_repository = repository

    def list_tenants(self) -> QuerySet[Tenant]:
        return self.tenant_repository.queryset()

    def get_by_db_alias(self, tenant_alias: str) -> Tenant:
        return self.tenant_repository.get_by_db_alias(tenant_alias)

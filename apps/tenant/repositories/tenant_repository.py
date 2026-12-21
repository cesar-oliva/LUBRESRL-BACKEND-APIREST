from django.db.models import QuerySet

from apps.common.abstracts.repository_django_base_abstract import (
    DjangoRepository,
)
from apps.tenant.models.tenant_model import Tenant


class TenantRepository(DjangoRepository[Tenant]):
    def __init__(self, db_alias: str) -> None:
        super().__init__(Tenant, db_alias)

    def get_by_db_alias(self, tenant_alias: str) -> Tenant:
        return Tenant.objects.using(self.db_alias).get(db_alias=tenant_alias)

    def queryset(self) -> QuerySet[Tenant]:
        return super().queryset().order_by("cuit")

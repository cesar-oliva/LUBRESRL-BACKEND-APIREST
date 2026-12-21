from django.db.models import QuerySet

from apps.rrhh.models.social_security_model import SocialSecurity
from apps.rrhh.repositories.social_security_repository import (
    SocialSecurityRepository,
)
from apps.tenant.utils.tenant_context_util import getCurrentTenant


class SocialSecurityService:
    @staticmethod
    def get_all_social_security() -> QuerySet[SocialSecurity]:
        return SocialSecurityRepository(getCurrentTenant()).get_all()

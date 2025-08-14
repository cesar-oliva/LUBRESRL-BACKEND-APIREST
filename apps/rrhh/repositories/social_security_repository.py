from apps.rrhh.models.social_security_model import SocialSecurity
from apps.tenant.utils.tenant_context_util import getCurrentTenant


class SocialSecurityRepository:

    @staticmethod
    def get_all():
        return SocialSecurity.objects.using(getCurrentTenant()).all()

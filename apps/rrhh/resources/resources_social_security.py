from import_export import resources
from rrhh.models.models_social_security import SocialSecurity

class SocialSecurityResource(resources.ModelResource):

    class Meta:
        model = SocialSecurity
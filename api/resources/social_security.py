from import_export import resources
from api.models.social_security import SocialSecurity

class SocialSecurityResource(resources.ModelResource):

    class Meta:
        model = SocialSecurity
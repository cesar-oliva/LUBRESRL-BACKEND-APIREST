from import_export import resources
from api.models.socialSecurity import SocialSecurity

class SocialSecurityResource(resources.ModelResource):

    class Meta:
        model = SocialSecurity
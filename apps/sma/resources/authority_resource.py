from import_export import resources
from apps.sma.models.authority_model import Authority

class AuthorityResource(resources.ModelResource):

    class Meta:
        model = Authority
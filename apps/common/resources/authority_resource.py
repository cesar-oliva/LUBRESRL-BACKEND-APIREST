from import_export import resources
from apps.common.models.authority_model import Authority

class AuthorityResource(resources.ModelResource):

    class Meta:
        model = Authority
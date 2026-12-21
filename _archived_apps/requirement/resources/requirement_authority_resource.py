from import_export import resources
from apps.requirement.models.requirement_authority_model import (
    RequirementAuthority,
)


class RequirementAuthorityResource(resources.ModelResource):

    class Meta:
        model = RequirementAuthority

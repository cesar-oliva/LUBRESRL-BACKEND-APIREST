from import_export import resources, fields
from apps.requirement.models.requirement_source_model import RequirementSource


class RequirementSourceResource(resources.ModelResource):

    class Meta:
        model = RequirementSource

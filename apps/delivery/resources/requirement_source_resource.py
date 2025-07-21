from import_export import resources
from apps.delivery.models.requirement_source_model import RequirementSource

class RequirementSourceResource(resources.ModelResource):

    class Meta:
        model = RequirementSource
        
    
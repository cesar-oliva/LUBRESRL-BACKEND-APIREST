from import_export import resources
from apps.delivery.models.requirement_category_model import RequirementCategory


class RequirementCategoryResource(resources.ModelResource):

    class Meta:
        model = RequirementCategory

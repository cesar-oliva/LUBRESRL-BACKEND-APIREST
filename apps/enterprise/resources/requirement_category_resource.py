from import_export import resources
from apps.enterprise.models.requirement_category_model import (
    RequirementCategory,
)


class RequirementCategoryResource(resources.ModelResource):

    class Meta:
        model = RequirementCategory

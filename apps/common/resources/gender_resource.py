from import_export import resources
from apps.common.models.gender_model import Gender


class GenderResource(resources.ModelResource):

    class Meta:
        model = Gender

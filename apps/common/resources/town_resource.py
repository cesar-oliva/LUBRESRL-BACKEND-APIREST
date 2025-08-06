from import_export import resources
from apps.common.models.town_model import Town


class TownResource(resources.ModelResource):

    class Meta:
        model = Town

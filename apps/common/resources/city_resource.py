from import_export import resources
from apps.common.models.city_model import City


class CityResource(resources.ModelResource):

    class Meta:
        model = City

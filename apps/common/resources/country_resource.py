from import_export import resources
from apps.common.models.country_model import Country


class CountryResource(resources.ModelResource):

    class Meta:
        model = Country

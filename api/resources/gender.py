from import_export import resources
from api.models.gender import Gender

class GenderResource(resources.ModelResource):

    class Meta:
        model = Gender
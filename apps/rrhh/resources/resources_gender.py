from import_export import resources
from rrhh.models.models_gender import Gender

class GenderResource(resources.ModelResource):

    class Meta:
        model = Gender
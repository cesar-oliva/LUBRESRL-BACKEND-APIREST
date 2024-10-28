from import_export import resources
from api.models.models_departament import Departament

class DepartamentResource(resources.ModelResource):

    class Meta:
        model = Departament
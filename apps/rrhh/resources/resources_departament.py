from import_export import resources
from rrhh.models.models_departament import Departament

class DepartamentResource(resources.ModelResource):

    class Meta:
        model = Departament
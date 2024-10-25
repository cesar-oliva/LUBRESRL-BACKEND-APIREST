from import_export import resources
from api.models.departament import Departament

class DepartamentResource(resources.ModelResource):

    class Meta:
        model = Departament
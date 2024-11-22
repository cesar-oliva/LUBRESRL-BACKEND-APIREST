from import_export import resources
from company.models.departament import Departament

class DepartamentResource(resources.ModelResource):

    class Meta:
        model = Departament
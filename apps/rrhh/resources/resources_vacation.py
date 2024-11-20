from import_export import resources
from rrhh.models.models_vacation import Vacation

class VacationResource(resources.ModelResource):

    class Meta:
        model = Vacation
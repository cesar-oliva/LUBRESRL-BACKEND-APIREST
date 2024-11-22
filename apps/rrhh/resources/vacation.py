from import_export import resources
from rrhh.models.vacation import Vacation

class VacationResource(resources.ModelResource):

    class Meta:
        model = Vacation
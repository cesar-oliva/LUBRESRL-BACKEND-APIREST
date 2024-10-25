from import_export import resources
from api.models.vacation import Vacation

class VacationResource(resources.ModelResource):

    class Meta:
        model = Vacation
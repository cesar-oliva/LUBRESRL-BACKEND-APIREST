from import_export import resources
from rrhh.models.models_workstation import Workstation

class WorkstationResource(resources.ModelResource):

    class Meta:
        model = Workstation
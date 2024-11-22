from import_export import resources
from company.models.workstation import Workstation

class WorkstationResource(resources.ModelResource):

    class Meta:
        model = Workstation
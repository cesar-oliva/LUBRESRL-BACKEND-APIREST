from import_export import resources
from apps.enterprise.models.workstation_model import Workstation


class WorkstationResource(resources.ModelResource):

    class Meta:
        model = Workstation

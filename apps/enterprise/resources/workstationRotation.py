from import_export import resources
from enterprise.models.workstationRotation import WorkstationRotation

class WorkstationRotationResource(resources.ModelResource):

    class Meta:
        model = WorkstationRotation
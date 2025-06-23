from import_export import resources
from apps.enterprise.models.workstationRotation import WorkstationRotation

class WorkstationRotationResource(resources.ModelResource):

    class Meta:
        model = WorkstationRotation
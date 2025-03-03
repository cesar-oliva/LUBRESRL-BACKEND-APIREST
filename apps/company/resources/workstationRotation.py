from import_export import resources
from company.models.workstationRotation import WorkstationRotation

class WorkstationRotationResource(resources.ModelResource):

    class Meta:
        model = WorkstationRotation
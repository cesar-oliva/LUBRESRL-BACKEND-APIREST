from import_export import resources
from apps.enterprise.models.workstation_rotation_model import (
    WorkstationRotation,
)


class WorkstationRotationResource(resources.ModelResource):

    class Meta:
        model = WorkstationRotation

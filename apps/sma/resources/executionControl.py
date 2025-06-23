from import_export import resources
from apps.sma.models.executionControl import ExecutionControl

class ExecutionControlResource(resources.ModelResource):

    class Meta:
        model = ExecutionControl
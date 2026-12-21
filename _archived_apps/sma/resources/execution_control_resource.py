from import_export import resources
from apps.sma.models.execution_control_model import ExecutionControl


class ExecutionControlResource(resources.ModelResource):

    class Meta:
        model = ExecutionControl

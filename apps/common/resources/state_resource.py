from import_export import resources
from apps.common.models.state_model import State


class StateResource(resources.ModelResource):

    class Meta:
        model = State

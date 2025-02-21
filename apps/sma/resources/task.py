from import_export import resources
from sma.models.task import Task

class TaskResource(resources.ModelResource):

    class Meta:
        model = Task
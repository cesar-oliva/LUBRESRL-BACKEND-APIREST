from import_export import resources
from apps.sma.models.taskToDo import TaskToDo

class TaskToDoResource(resources.ModelResource):

    class Meta:
        model = TaskToDo
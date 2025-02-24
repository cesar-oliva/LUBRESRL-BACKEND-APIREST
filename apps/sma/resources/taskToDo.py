from import_export import resources
from sma.models.taskToDo import TaskToDo

class TaskToDoResource(resources.ModelResource):

    class Meta:
        model = TaskToDo
from import_export import resources
from apps.sma.models.task_to_do_model import TaskToDo


class TaskToDoResource(resources.ModelResource):

    class Meta:
        model = TaskToDo

from rest_framework import viewsets
from apps.sma.models.task_to_do_model import TaskToDo
from apps.sma.serializers.task_to_do_serializer import TaskToDoSerializer


# Create your views here.
class TaskToDoViewSet(viewsets.ModelViewSet):
    queryset = TaskToDo.objects.all()
    serializer_class = TaskToDoSerializer

from rest_framework import viewsets
from apps.sma.models.taskToDo import TaskToDo
from apps.sma.serializers.taskToDo import SerializerTaskToDo

# Create your views here.
class TaskToDoViewSet(viewsets.ModelViewSet):
    queryset = TaskToDo.objects.all()
    serializer_class = SerializerTaskToDo

from rest_framework import viewsets
from sma.models.task import Task
from sma.serializers.task import SerializerTask

# Create your views here.
class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = SerializerTask

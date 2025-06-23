from rest_framework import viewsets
from apps.training.models.trainer import Trainer  
from apps.training.serializers.trainer import SerializerTrainer

# Create your views here.
class TrainerViewSet(viewsets.ModelViewSet):
    queryset = Trainer.objects.all()
    serializer_class = SerializerTrainer

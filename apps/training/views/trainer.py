from rest_framework import viewsets
from training.models.trainer import Trainer  
from training.serializers.trainer import SerializerTrainer

# Create your views here.
class TrainerViewSet(viewsets.ModelViewSet):
    queryset = Trainer.objects.all()
    serializer_class = SerializerTrainer

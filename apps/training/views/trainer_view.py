from rest_framework import viewsets
from apps.training.models.trainer_model import Trainer  
from apps.training.serializers.trainer_serializer import SerializerTrainer

# Create your views here.
class TrainerViewSet(viewsets.ModelViewSet):
    queryset = Trainer.objects.all()
    serializer_class = SerializerTrainer

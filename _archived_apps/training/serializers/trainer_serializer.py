from rest_framework import serializers
from apps.training.models.trainer_model import Trainer


class SerializerTrainer(serializers.ModelSerializer):
    class Meta:
        model = Trainer
        fields = "__all__"
        depth = 2  # indica que debe mostrar las realaciones

from rest_framework import serializers
from apps.sma.models.fire_extinguisher_model import FireExtinguisher

class FireExtinguisherSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = FireExtinguisher
        fields = '__all__'

        
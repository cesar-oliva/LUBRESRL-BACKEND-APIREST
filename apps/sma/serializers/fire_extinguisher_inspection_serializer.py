from rest_framework import serializers
from apps.sma.models.fire_extinguisher_inspection_model import FireExtinguisherInspection

class FireExtinguisherInspectionSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = FireExtinguisherInspection
        fields = '__all__'
        
from rest_framework import serializers
from api.models.models_vacation_trip import VacationTrip

class SerializerVacationTrip(serializers.ModelSerializer):
    class Meta:
        model = VacationTrip
        fields = '__all__'
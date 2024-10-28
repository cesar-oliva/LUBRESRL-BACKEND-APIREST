from rest_framework import serializers
from api.models.models_gender import Gender

class SerializerGender(serializers.ModelSerializer):
    class Meta:
        model = Gender
        fields = '__all__'
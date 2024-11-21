from rest_framework import serializers
from common.models.models_gender import Gender

class SerializerGender(serializers.ModelSerializer):
    class Meta:
        model = Gender
        fields = '__all__'
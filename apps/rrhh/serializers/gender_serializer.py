from rest_framework import serializers
from apps.common.models.gender_model import Gender


class SerializerGender(serializers.ModelSerializer):

    class Meta:
        model = Gender
        fields = ["id", "code", "description"]

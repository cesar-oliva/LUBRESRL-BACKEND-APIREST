from rest_framework import serializers
from apps.common.models.gender_model import Gender


class GenderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Gender
        fields = "__all__"

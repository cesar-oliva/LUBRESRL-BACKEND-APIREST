from rest_framework import serializers
from apps.quality.models import FindingType


class FindingTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = FindingType
        fields = "__all__"


from rest_framework import serializers
from apps.quality.models import DueDateChange, NonConformityHistory


class NonConformityHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = NonConformityHistory
        fields = "__all__"


class DueDateChangeSerializer(serializers.ModelSerializer):
    class Meta:
        model = DueDateChange
        fields = "__all__"


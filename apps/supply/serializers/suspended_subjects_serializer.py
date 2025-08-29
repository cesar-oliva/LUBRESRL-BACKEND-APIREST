from rest_framework import serializers
from apps.supply.enums.suspended_subjects_choice_enum import SuspendedSubjectsChoice

class SuspendedSubjectsSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField()
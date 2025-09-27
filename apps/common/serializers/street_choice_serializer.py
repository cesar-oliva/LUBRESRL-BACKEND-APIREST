from rest_framework import serializers

class StreetChoiceSerializer(serializers.Serializer):
    id = serializers.CharField()
    name = serializers.CharField()


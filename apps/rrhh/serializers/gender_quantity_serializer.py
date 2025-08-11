from rest_framework import serializers


class GenderQuantity(serializers.Serializer):
    female = serializers.IntegerField()

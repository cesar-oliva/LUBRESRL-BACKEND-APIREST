from rest_framework import serializers

class AddressChoiceSerializer(serializers.Serializer):
    id = serializers.CharField()
    name = serializers.CharField()





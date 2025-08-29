from rest_framework import serializers
from apps.supply.enums.letter_type_choice_enum import LetterTypeChoice

class LetterTypeSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField()
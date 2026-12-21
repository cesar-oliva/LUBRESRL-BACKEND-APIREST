from rest_framework import serializers
from apps.supply.enums.document_type_choice_enum import DocumentTypeChoice

class DocumentTypeSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField()
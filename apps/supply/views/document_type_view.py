from rest_framework import viewsets
from rest_framework.response import Response
from apps.supply.enums.document_type_choice_enum import DocumentTypeChoice
from apps.supply.serializers.document_type_serializer import DocumentTypeSerializer
from rest_framework.permissions import AllowAny

class DocumentTypeViewSet(viewsets.ViewSet):
    """
    Devuelve la lista de tipos de documentos disponibles (Enum).
    """
    permission_classes = [AllowAny]
    
    def list(self, request):
        data = [{"id": choice.value, "name": choice.label} for choice in DocumentTypeChoice]
        serializer = DocumentTypeSerializer(data, many=True)
        return Response(serializer.data)
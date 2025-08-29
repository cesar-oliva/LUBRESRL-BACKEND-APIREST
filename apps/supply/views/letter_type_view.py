from rest_framework import viewsets
from rest_framework.response import Response
from apps.supply.enums.letter_type_choice_enum import LetterTypeChoice
from apps.supply.serializers.letter_type_serializer import LetterTypeSerializer
from rest_framework.permissions import AllowAny

class LetterTypeViewSet(viewsets.ViewSet):
    """
    Devuelve la lista de tipos de documentos disponibles (Enum).
    """
    permission_classes = [AllowAny]
    
    def list(self, request):
        data = [{"id": choice.value, "name": choice.label} for choice in LetterTypeChoice]
        serializer = LetterTypeSerializer(data, many=True)
        return Response(serializer.data)
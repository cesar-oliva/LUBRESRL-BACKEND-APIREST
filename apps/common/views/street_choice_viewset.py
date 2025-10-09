from rest_framework import viewsets
from rest_framework.response import Response
from apps.common.enums.street_type_choice_enum import StreetTypeChoice
from apps.common.serializers.street_choice_serializer import StreetChoiceSerializer 
from rest_framework.permissions import AllowAny

class StreetChoicesViewSet(viewsets.ViewSet):
    """
    Devuelve la lista de tipos de documentos disponibles (Enum).
    """
    permission_classes = [AllowAny]
    
    def list(self, request):
        data = [{"id": choice.value, "name": choice.label} for choice in StreetTypeChoice]
        serializer = StreetChoiceSerializer(data, many=True)
        return Response(serializer.data)
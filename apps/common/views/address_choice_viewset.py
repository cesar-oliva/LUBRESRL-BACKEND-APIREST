from rest_framework import viewsets
from rest_framework.response import Response
from apps.common.enums.address_type_choice_enum import AddressTypeChoice
from apps.common.serializers.address_choice_serializer import AddressChoiceSerializer 
from rest_framework.permissions import AllowAny

class AddressChoicesViewSet(viewsets.ViewSet):
    """
    Devuelve la lista de tipos de documentos disponibles (Enum).
    """
    permission_classes = [AllowAny]
    
    def list(self, request):
        data = [{"id": choice.value, "name": choice.label} for choice in AddressTypeChoice]
        serializer = AddressChoiceSerializer(data, many=True)
        return Response(serializer.data)
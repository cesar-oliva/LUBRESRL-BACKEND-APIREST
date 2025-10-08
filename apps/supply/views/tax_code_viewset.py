from rest_framework import viewsets
from rest_framework.response import Response
from apps.supply.enums.tax_code_choice_enum import TaxCodeChoice
from apps.supply.serializers.tax_code_serializer import TaxCodeSerializer
from rest_framework.permissions import AllowAny

class TaxCodeViewSet(viewsets.ViewSet):
    """
    Devuelve la lista de tipos de documentos disponibles (Enum).
    """
    permission_classes = [AllowAny]
    
    def list(self, request):
        data = [{"id": choice.value, "name": choice.label} for choice in TaxCodeChoice]
        serializer = TaxCodeSerializer(data, many=True)
        return Response(serializer.data)
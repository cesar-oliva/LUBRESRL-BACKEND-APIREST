from rest_framework import viewsets
from rest_framework.response import Response
from apps.supply.enums.tax_payer_choice_enum import TaxPayerChoice
from apps.supply.serializers.tax_payer_serializer import TaxPayerSerializer
from rest_framework.permissions import AllowAny

class TaxPayerViewSet(viewsets.ViewSet):
    """
    Devuelve la lista de tipos de documentos disponibles (Enum).
    """
    permission_classes = [AllowAny]
    
    def list(self, request):
        data = [{"id": choice.value, "name": choice.label} for choice in TaxPayerChoice]
        serializer = TaxPayerSerializer(data, many=True)
        return Response(serializer.data)
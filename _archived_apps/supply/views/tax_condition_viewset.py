from rest_framework import viewsets
from rest_framework.response import Response
from apps.supply.enums.tax_condition_choice_enum import TaxConditionChoice
from apps.supply.serializers.tax_condition_serializer import TaxConditionSerializer
from rest_framework.permissions import AllowAny

class TaxConditionViewSet(viewsets.ViewSet):
    """
    Devuelve la lista de tipos de documentos disponibles (Enum).
    """
    permission_classes = [AllowAny]
    
    def list(self, request):
        data = [{"id": choice.value, "name": choice.label} for choice in TaxConditionChoice]
        serializer = TaxConditionSerializer(data, many=True)
        return Response(serializer.data)
from rest_framework import viewsets
from rest_framework.response import Response
from apps.supply.enums.receipt_type_choice_enum import ReceiptTypeChoice
from apps.supply.serializers.receipt_type_serializer import ReceiptTypeSerializer
from rest_framework.permissions import AllowAny

class ReceiptTypeViewSet(viewsets.ViewSet):
    """
    Devuelve la lista de tipos de documentos disponibles (Enum).
    """
    permission_classes = [AllowAny]
    
    def list(self, request):
        data = [{"id": choice.value, "name": choice.label} for choice in ReceiptTypeChoice]
        serializer = ReceiptTypeSerializer(data, many=True)
        return Response(serializer.data)
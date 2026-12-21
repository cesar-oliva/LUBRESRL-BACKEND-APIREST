from rest_framework import viewsets
from rest_framework.response import Response
from apps.supply.enums.suspended_subjects_choice_enum import SuspendedSubjectsChoice
from apps.supply.serializers.suspended_subjects_serializer import SuspendedSubjectsSerializer
from rest_framework.permissions import AllowAny

class SuspendedSubjectsViewSet(viewsets.ViewSet):
    """
    Devuelve la lista de tipos de documentos disponibles (Enum).
    """
    permission_classes = [AllowAny]
    
    def list(self, request):
        data = [{"id": choice.value, "name": choice.label} for choice in SuspendedSubjectsChoice]
        serializer = SuspendedSubjectsSerializer(data, many=True)
        return Response(serializer.data)
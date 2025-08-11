from rest_framework import viewsets
from apps.rrhh.services.vacationSummaryService import VacationSummaryService
from apps.rrhh.serializers.vacation_summary_serializer import (
    SerializerVacationSummary,
)


# Create your views here.
class VacationSummaryViewSet(viewsets.ModelViewSet):
    serializer_class = SerializerVacationSummary

    def get_queryset(self):
        return VacationSummaryService.get_all_vacation_Summary()

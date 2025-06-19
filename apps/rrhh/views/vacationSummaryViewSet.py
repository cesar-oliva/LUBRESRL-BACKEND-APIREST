from rest_framework import viewsets
from rrhh.services.vacationSummaryService import VacationSummaryService
from rrhh.serializers.vacationSummary import SerializerVacationSummary

# Create your views here.
class VacationSummaryViewSet(viewsets.ModelViewSet):
    serializer_class = SerializerVacationSummary
    
    def get_queryset(self):
        return VacationSummaryService.get_all_vacation_Summary()

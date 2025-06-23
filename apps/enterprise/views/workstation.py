from rest_framework import viewsets
from company.models.workstation import Workstation
from company.serializers.workstation import SerializerWorkstation

# Create your views here.
class WorkstationViewSet(viewsets.ModelViewSet):
    queryset =Workstation.objects.all()
    serializer_class = SerializerWorkstation

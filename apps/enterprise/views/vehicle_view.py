from rest_framework import viewsets
from apps.enterprise.models.vehicle_model import Vehicle
from apps.enterprise.serializers.vehicle_serializer import VehicleSerializer

# Create your views here.
class VehicleViewSet(viewsets.ModelViewSet):
    queryset = Vehicle.objects.all()
    serializer_class = VehicleSerializer

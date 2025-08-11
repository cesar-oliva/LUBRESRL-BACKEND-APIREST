from rest_framework import viewsets
from apps.delivery.models.vehicle_model import Vehicle
from apps.delivery.serializers.vehicle_serializer import VehicleSerializer


# Create your views here.
class VehicleViewSet(viewsets.ModelViewSet):
    queryset = Vehicle.objects.all()
    serializer_class = VehicleSerializer

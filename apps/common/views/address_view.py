from rest_framework import viewsets
from apps.common.models.address_model import Address
from apps.common.serializers.address_serializer import SerializerAddress


# Create your views here.
class AddressViewSet(viewsets.ModelViewSet):
    queryset = Address.objects.all()
    serializer_class = SerializerAddress

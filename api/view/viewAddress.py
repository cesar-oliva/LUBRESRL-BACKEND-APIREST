from rest_framework import viewsets
from api.models.address import Address
from api.serializer.serializerAddress import SerializerAddress

# Create your views here.
class AddressViewSet(viewsets.ModelViewSet):
    queryset =Address.objects.all()
    serializer_class = SerializerAddress

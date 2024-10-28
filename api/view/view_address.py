from rest_framework import viewsets
from api.models.models_address import Address
from api.serializer.serializer_address import SerializerAddress

# Create your views here.
class AddressViewSet(viewsets.ModelViewSet):
    queryset =Address.objects.all()
    serializer_class = SerializerAddress

from rest_framework import viewsets
from common.models.address import Address
from common.serializers.address import SerializerAddress

# Create your views here.
class AddressViewSet(viewsets.ModelViewSet):
    queryset =Address.objects.all()
    serializer_class = SerializerAddress

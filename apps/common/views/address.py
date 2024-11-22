from rest_framework import viewsets
from common.models.models_address import Address
from common.serializers.serializer_address import SerializerAddress

# Create your views here.
class AddressViewSet(viewsets.ModelViewSet):
    queryset =Address.objects.all()
    serializer_class = SerializerAddress

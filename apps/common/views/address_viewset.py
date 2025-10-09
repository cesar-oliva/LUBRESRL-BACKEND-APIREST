from rest_framework import viewsets
from apps.common.models.address_model import Address
from apps.common.serializers.address_serializer import AddressSerializer
from rest_framework.permissions import AllowAny

class AddressViewSet(viewsets.ModelViewSet):
    permission_classes = [AllowAny]
    queryset = Address.objects.all()
    serializer_class = AddressSerializer

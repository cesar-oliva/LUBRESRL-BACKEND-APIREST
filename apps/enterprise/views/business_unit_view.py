from rest_framework import viewsets
from apps.enterprise.models.business_unit_model import BusinessUnit
from apps.enterprise.serializers.business_unit_serializer import (
    BusinessUnitSerializer,
)


# Create your views here.
class BusinessUnitViewSet(viewsets.ModelViewSet):
    queryset = BusinessUnit.objects.all()
    serializer_class = BusinessUnitSerializer

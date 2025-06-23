from rest_framework import viewsets
from apps.enterprise.models.businessUnit import BusinessUnit
from apps.enterprise.serializers.businessUnit import SerializerBusinessUnit

# Create your views here.
class BusinessUnitViewSet(viewsets.ModelViewSet):
    queryset = BusinessUnit.objects.all()
    serializer_class = SerializerBusinessUnit

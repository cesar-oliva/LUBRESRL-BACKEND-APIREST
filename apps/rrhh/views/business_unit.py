from rest_framework import viewsets
from rrhh.models.business_unit import BusinessUnit
from rrhh.serializers.business_unit import SerializerBusinessUnit

# Create your views here.
class BusinessUnitViewSet(viewsets.ModelViewSet):
    queryset = BusinessUnit.objects.all()
    serializer_class = SerializerBusinessUnit

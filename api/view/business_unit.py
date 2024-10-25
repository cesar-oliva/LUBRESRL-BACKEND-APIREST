from rest_framework import viewsets
from api.models.business_unit import BusinessUnit
from api.serializer.business_unit import SerializerBusinessUnit

# Create your views here.
class BusinessUnitViewSet(viewsets.ModelViewSet):
    queryset = BusinessUnit.objects.all()
    serializer_class = SerializerBusinessUnit

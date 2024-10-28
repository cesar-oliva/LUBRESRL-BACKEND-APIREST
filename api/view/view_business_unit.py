from rest_framework import viewsets
from api.models.models_business_unit import BusinessUnit
from api.serializer.serializer_business_unit import SerializerBusinessUnit

# Create your views here.
class BusinessUnitViewSet(viewsets.ModelViewSet):
    queryset = BusinessUnit.objects.all()
    serializer_class = SerializerBusinessUnit

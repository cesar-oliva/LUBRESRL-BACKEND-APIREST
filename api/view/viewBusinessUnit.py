from rest_framework import viewsets
from api.models.businessUnit import BusinessUnit
from api.serializer.serializerBusinessUnit import SerializerBusinessUnit

# Create your views here.
class BusinessUnitViewSet(viewsets.ModelViewSet):
    queryset = BusinessUnit.objects.all()
    serializer_class = SerializerBusinessUnit

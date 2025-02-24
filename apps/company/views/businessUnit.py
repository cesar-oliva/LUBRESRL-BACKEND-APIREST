from rest_framework import viewsets
from company.models.businessUnit import BusinessUnit
from company.serializers.businessUnit import SerializerBusinessUnit

# Create your views here.
class BusinessUnitViewSet(viewsets.ModelViewSet):
    queryset = BusinessUnit.objects.all()
    serializer_class = SerializerBusinessUnit

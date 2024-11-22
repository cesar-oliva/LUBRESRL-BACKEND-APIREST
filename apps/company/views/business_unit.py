from rest_framework import viewsets
from company.models.business_unit import BusinessUnit
from company.serializers.business_unit import SerializerBusinessUnit

# Create your views here.
class BusinessUnitViewSet(viewsets.ModelViewSet):
    queryset = BusinessUnit.objects.all()
    serializer_class = SerializerBusinessUnit

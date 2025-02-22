from rest_framework import viewsets
from rrhh.models.typeOfContract import TypeOfContract
from rrhh.serializers.typeOfContract import SerializerTypeOfContract

# Create your views here.
class TypeOfContractViewSet(viewsets.ModelViewSet):
    queryset = TypeOfContract.objects.all()
    serializer_class = SerializerTypeOfContract

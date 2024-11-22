from rest_framework import viewsets
from rrhh.models.type_of_contract import TypeOfContract
from rrhh.serializers.type_of_contract import SerializerTypeOfContract

# Create your views here.
class TypeOfContractViewSet(viewsets.ModelViewSet):
    queryset = TypeOfContract.objects.all()
    serializer_class = SerializerTypeOfContract

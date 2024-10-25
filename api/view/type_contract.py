from rest_framework import viewsets
from api.models.type_contract import TypeContract
from api.serializer.type_contract import SerializerTypeContract

# Create your views here.
class TypeContractViewSet(viewsets.ModelViewSet):
    queryset = TypeContract.objects.all()
    serializer_class = SerializerTypeContract

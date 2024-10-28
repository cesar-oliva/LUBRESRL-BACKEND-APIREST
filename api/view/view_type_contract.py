from rest_framework import viewsets
from api.models.models_type_contract import TypeContract
from api.serializer.serializer_type_contract import SerializerTypeContract

# Create your views here.
class TypeContractViewSet(viewsets.ModelViewSet):
    queryset = TypeContract.objects.all()
    serializer_class = SerializerTypeContract

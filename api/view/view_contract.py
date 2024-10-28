from rest_framework import viewsets
from api.models.models_contract import Contract
from api.serializer.serializer_contract import SerializerContract

# Create your views here.
class ContractViewSet(viewsets.ModelViewSet):
    queryset = Contract.objects.all()
    serializer_class = SerializerContract

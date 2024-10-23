from rest_framework import viewsets
from api.models.contract import Contract
from api.serializer.serializerContract import SerializerContract

# Create your views here.
class ContractViewSet(viewsets.ModelViewSet):
    queryset = Contract.objects.all()
    serializer_class = SerializerContract

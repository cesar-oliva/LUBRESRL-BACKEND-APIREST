from rest_framework import viewsets
from rrhh.models.models_contract import Contract
from rrhh.serializers.serializer_contract import SerializerContract

# Create your views here.
class ContractViewSet(viewsets.ModelViewSet):
    queryset = Contract.objects.all()
    serializer_class = SerializerContract

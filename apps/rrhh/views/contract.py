from rest_framework import viewsets
from rrhh.models.contract import Contract
from rrhh.serializers.contract import SerializerContract

# Create your views here.
class ContractViewSet(viewsets.ModelViewSet):
    queryset = Contract.objects.all()
    serializer_class = SerializerContract

from rest_framework import viewsets
from api.models.typeContract import TypeContract
from api.serializer.serializerTypeContract import SerializerTypeContract

# Create your views here.
class TypeContractViewSet(viewsets.ModelViewSet):
    queryset = TypeContract.objects.all()
    serializer_class = SerializerTypeContract

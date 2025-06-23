from rest_framework import viewsets
from apps.rrhh.serializers.typeOfContract import SerializerTypeOfContract
from apps.rrhh.services.typeOfContractService import TypeOfContractService

class TypeOfContractViewSet(viewsets.ModelViewSet):
    serializer_class = SerializerTypeOfContract

    def get_queryset(self):
        return TypeOfContractService.get_all_types()

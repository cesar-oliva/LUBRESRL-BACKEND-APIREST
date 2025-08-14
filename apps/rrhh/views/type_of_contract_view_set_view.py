from rest_framework import viewsets
from apps.rrhh.serializers.type_of_contract_serializer import (
    SerializerTypeOfContract,
)
from apps.rrhh.services.type_of_contract_service import TypeOfContractService


class TypeOfContractViewSet(viewsets.ModelViewSet):
    serializer_class = SerializerTypeOfContract

    def get_queryset(self):
        return TypeOfContractService.get_all_types()

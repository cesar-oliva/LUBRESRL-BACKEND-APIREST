from rest_framework import viewsets
from rest_framework.pagination import LimitOffsetPagination
from apps.supply.models.income_tax_regimen_model import IncomeTaxRegimen
from apps.supply.serializers.income_tax_regimen_serializer import IncomeTaxRegimenSerializer

class IncomeTaxRegimenViewSet(viewsets.ModelViewSet):
    serializer_class = IncomeTaxRegimenSerializer

    def get_queryset(self):
        return IncomeTaxRegimen.objects.all()

   
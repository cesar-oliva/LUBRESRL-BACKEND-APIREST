from rest_framework import viewsets
from rest_framework.pagination import LimitOffsetPagination
from apps.supply.models.tax_regimen_model import TaxRegimen
from apps.supply.serializers.tax_regimen_serializer import TaxRegimenSerializer

class TaxRegimenViewSet(viewsets.ModelViewSet):
    serializer_class = TaxRegimenSerializer

    def get_queryset(self):
        return TaxRegimen.objects.all()

   
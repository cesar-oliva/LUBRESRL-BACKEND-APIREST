from rest_framework import viewsets
from apps.supply.models.supplier_withholding_model import SupplierWithholding
from apps.supply.serializers.supplier_withholding_serializer import SupplierWithholdingSerializer

class SupplierWithholdingViewSet(viewsets.ModelViewSet):
    queryset = SupplierWithholding.objects.all()
    serializer_class = SupplierWithholdingSerializer
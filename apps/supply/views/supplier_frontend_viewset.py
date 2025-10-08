from rest_framework import viewsets, status
from apps.supply.serializers.supplier_frontend_serializer import SupplierFrontendSerializer
from apps.supply.models.supplier_model import Supplier


class SupplierFrontendViewSet(viewsets.ModelViewSet):
    queryset = Supplier.objects.all().order_by("name")
    serializer_class = SupplierFrontendSerializer
    lookup_field = "document_number"

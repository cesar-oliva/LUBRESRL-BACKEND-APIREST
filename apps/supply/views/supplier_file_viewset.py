from rest_framework import viewsets
from apps.common.exceptions.errors import AppError
from apps.supply.models.supplier_file_model import SupplierFile
from apps.supply.serializers.supplier_file_serializer import SupplierFileSerializer

class SupplierFileViewSet(viewsets.ModelViewSet):
    queryset = SupplierFile.objects.all().order_by("-uploaded_at")
    serializer_class = SupplierFileSerializer
    
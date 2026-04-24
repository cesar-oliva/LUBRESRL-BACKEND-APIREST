from rest_framework import viewsets
from drf_spectacular.utils import extend_schema, extend_schema_view
from apps.common.exceptions.errors import AppError
from apps.supply.models.supplier_file_model import SupplierFile
from apps.supply.serializers.supplier_file_serializer import SupplierFileSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework import mixins, viewsets

@extend_schema_view(
    list=extend_schema(
        summary="Listar archivos subidos de proveedores",
        description="Devuelve todos los archivos de proveedores ordenados por fecha de subida (más recientes primero).",
    ),
)
class SupplierFileViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    """
    ViewSet de archivos de proveedores.

    Responsabilidades:
    - Listado ordenado por fecha de carga
    """
    queryset = SupplierFile.objects.all().order_by("-uploaded_at")
    serializer_class = SupplierFileSerializer
    #permission_classes = [IsAuthenticated]
    

    
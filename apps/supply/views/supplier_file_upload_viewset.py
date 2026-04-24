import calendar
import datetime
from decimal import Decimal

from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.permissions import IsAuthenticated

from apps.common.exceptions.errors import AppError

from apps.supply.services.supplier_file_upload_service import SupplierFileUploadService


class SupplierFileUploadViewSet(viewsets.ViewSet):
    """
    Responsabilidad única:
    - Subir archivo .txt
    - Delegar procesamiento a services
    """
    permission_classes = [IsAuthenticated]
    parser_classes = (MultiPartParser, FormParser)

    # =========================================================
    # UPLOAD FILE
    # =========================================================
    def create(self, request):

        uploaded_file = request.FILES.get("supplierFile")

        if not uploaded_file:
            raise AppError(
                message="No se subió ningún archivo",
                code="file_not_provided",
                status=400,
            )

        if not uploaded_file.name.lower().endswith(".txt"):
            raise AppError(
                message="Formato incorrecto, se esperaba .txt",
                code="invalid_file_format",
                status=400,
            )

        service = SupplierFileUploadService()

        result = service.execute(uploaded_file)

        return Response(
            {
                "ok": True,
                "message": "Archivo procesado correctamente",
                "data": result,
            },
            status=status.HTTP_201_CREATED,
        )
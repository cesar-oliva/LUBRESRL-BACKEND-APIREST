import calendar
import datetime
from decimal import Decimal

from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.permissions import IsAuthenticated

from apps.common.exceptions.errors import AppError
from apps.supply.models.supplier_file_model import SupplierFile

from apps.supply.services.uploaded_supplier_tax_service import (
    UploadSupplierTaxService,
)
from apps.supply.services.supplier_file_service import SupplierFileService
from apps.supply.services.supplier_withholding_service import SupplierWithholdingService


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
        """
        POST /supplier-files-upload/
        (DRF usa create en ViewSet sin ModelViewSet)
        """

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

        raw = uploaded_file.read()

        # 🔥 SERVICE 1: parseo archivo
        result = UploadSupplierTaxService.process(
            raw,
            uploaded_file,
        )

        # 🔥 SERVICE 2: persistencia archivo
        supplier_file = SupplierFileService.create_file_record(result)

        # 🔥 SERVICE 3: update retenciones
        withholding_updates = SupplierWithholdingService.update_from_records(
            result.get("records", [])
        )

        return Response(
            {
                "ok": True,
                "message": "Archivo procesado correctamente",
                "data": result,
                "withholding_updates": withholding_updates,
            },
            status=status.HTTP_201_CREATED,
        )
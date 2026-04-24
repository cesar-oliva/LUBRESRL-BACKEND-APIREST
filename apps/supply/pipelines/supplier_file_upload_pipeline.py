import os
from datetime import datetime
from django.conf import settings

from apps.supply.parsers.supplier_file_parser import (
    parse_supplier_iibb_withholding_rates_from_txt
)
from apps.common.exceptions.errors import AppError

import logging
logger = logging.getLogger(__name__)


class SupplierFileUploadPipeline:

    @staticmethod
    def run(raw: bytes, uploaded_file=None):

        # =========================================================
        # 1. VALIDACIÓN
        # =========================================================
        if not raw:
            raise AppError(
                message="Archivo vacío",
                code="empty_file",
                status=400,
            )

        # =========================================================
        # 2. DECODING
        # =========================================================
        try:
            text = raw.decode("utf-8", errors="ignore")
        except Exception as e:
            raise AppError(
                message="Error al decodificar archivo",
                code="decode_error",
                status=400,
                details={"exception": str(e)}
            )

        # =========================================================
        # 3. PARSE
        # =========================================================
        try:
            records = parse_supplier_iibb_withholding_rates_from_txt(text)
        except Exception as e:
            raise AppError(
                message="Error al parsear archivo",
                code="parse_error",
                status=422,
                details={"exception": str(e)}
            )
        # =========================================================
        # 4. VALIDACIÓN RESULTADO
        # =========================================================
        if not records:
            raise AppError(
                message="No se encontraron registros válidos",
                code="empty_records",
                status=422,
            )

        return {
            "records": records,
            "raw": raw,
        }
import os
from datetime import datetime
from django.conf import settings

from apps.supply.parsers.supplier_file_parser import (
    parse_supplier_iibb_withholding_rates_from_txt
)
from apps.supply.builders.supplier_paths_builder import build_supplier_iibb_withholding_paths
from apps.common.utils.file_storage_util import save_raw_txt, save_json
from apps.common.exceptions.errors import AppError
from apps.common.exceptions.context import get_context

import logging
logger = logging.getLogger(__name__)

class SupplierUploadPipeline:

    @staticmethod
    def run(raw: bytes, uploaded_file=None):
        """
        Pipeline completo:
        1. Decode
        2. Parse
        3. Build paths
        4. Ensure directories
        5. Save files
        6. Return structured response
        """

        # =========================================================
        # 1. DECODE
        # =========================================================
        try:
            text = raw.decode("utf-8", errors="ignore")

        except Exception as e:
            raise AppError(
                message="Error al decodificar el archivo",
                code="file_decode_error",
                status=400,
                details={"exception": str(e)},
                context=get_context("raw_decode")
            )

        # =========================================================
        # 2. PARSE
        # =========================================================
        try:
            records = parse_supplier_iibb_withholding_rates_from_txt(text)

        except Exception as e:
            raise AppError(
                message="Error al parsear el archivo",
                code="file_parse_error",
                status=422,
                details={"exception": str(e)},
                context=get_context("parse")
            )

        # =========================================================
        # 3. BUILD PATHS
        # =========================================================
        try:
            folder_name = datetime.now().strftime("%Y-%m")

            base_dir = os.path.join(
                settings.MEDIA_ROOT,
                "documents",
                "supply",
                "withholding",
                folder_name
            )
            
            os.makedirs(base_dir, exist_ok=True)

            logger.info(f"MEDIA_ROOT={settings.MEDIA_ROOT}")
            logger.info(f"BASE_DIR={base_dir}")
            
            txt_path, json_path = build_supplier_iibb_withholding_paths(
                base_dir,
                folder_name
            )

        except Exception as e:
            raise AppError(
                message="Error al construir las rutas de almacenamiento",
                code="path_build_error",
                status=500,
                details={"exception": str(e)},
                context=get_context("path_build")
            )

        # =========================================================
        # 4. ENSURE DIRECTORY
        # =========================================================
        try:
            os.makedirs(base_dir, exist_ok=True)

        except Exception as e:
            raise AppError(
                message="Error al crear directorio",
                code="dir_create_error",
                status=500,
                details={"exception": str(e)},
                context=get_context("mkdir")
            )

        # =========================================================
        # 5. SAVE FILES
        # =========================================================
        try:
            save_raw_txt(txt_path, raw)
            save_json(json_path, records)

        except Exception as e:
            raise AppError(
                message="Error al guardar los archivos",
                code="file_save_error",
                status=500,
                details={"exception": str(e)},
                context=get_context("file_save")
            )

        # =========================================================
        # 6. RESPONSE
        # =========================================================
        return {
            "rows": len(records),
            "encoding": "utf-8",
            "folder": folder_name,
            "txt_file": txt_path,
            "json_file": json_path,
            "records": records,
        }
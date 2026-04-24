import os
from apps.common.exceptions.errors import AppError

from apps.supply.builders.supplier_file_paths_builder import SupplierFilePathBuilder
from apps.supply.infrastructure.storage_service_infraestructure import StorageService
from apps.supply.pipelines.supplier_file_upload_pipeline import SupplierFileUploadPipeline
from apps.supply.services.supplier_file_service import SupplierFileService
from apps.supply.services.supplier_withholding_gross_service import SupplierWithholdingGrossService


class SupplierFileUploadService:

    def __init__(self):
        self.file_service = SupplierFileService()
        self.withholding_service = SupplierWithholdingGrossService()

    def execute(self, uploaded_file):

        # =========================================================
        # 1. VALIDACIÓN ARCHIVO
        # =========================================================
        if not uploaded_file:
            raise AppError(
                message="Archivo no proporcionado",
                code="file_not_provided",
                status=400,
            )

        try:
            raw = uploaded_file.read()
        except Exception as e:
            raise AppError(
                message="Error al leer el archivo",
                code="file_read_error",
                status=400,
                details={"exception": str(e)}
            )

        # =========================================================
        # 2. PIPELINE
        # =========================================================
        try:
            parsed = SupplierFileUploadPipeline.run(raw)
        except Exception as e:
            raise AppError(
                message="Error al procesar el archivo",
                code="pipeline_error",
                status=422,
                details={"exception": str(e)}
            )

        # =========================================================
        # 3. PATHS
        # =========================================================
        try:
            paths = SupplierFilePathBuilder.build()
        except Exception as e:
            raise AppError(
                message="Error al construir rutas",
                code="path_error",
                status=500,
                details={"exception": str(e)}
            )

        # =========================================================
        # 4. STORAGE
        # =========================================================
        try:
            StorageService.ensure_dir(paths["base_dir"])
            StorageService.save_txt(paths["txt_path"], raw)
            StorageService.save_json(paths["json_path"], parsed["records"])
        except Exception as e:
            raise AppError(
                message="Error al guardar archivos",
                code="storage_error",
                status=500,
                details={"exception": str(e)}
            )

        # =========================================================
        # 5. DB
        # =========================================================
        try:
            supplier_file = self.file_service.create_file_record({
                "file_path": paths["txt_path"],
                "processed": True,
                "log": f"Filas: {len(parsed['records'])}"
            })
        except Exception as e:
            raise AppError(
                message="Error al guardar registro del archivo",
                code="db_error",
                status=500,
                details={"exception": str(e)}
            )

        # =========================================================
        # 6. NEGOCIO
        # =========================================================
        try:
            withholding_updates = self.withholding_service.update_from_records(
                parsed["records"]
            )
        except Exception as e:
            raise AppError(
                message="Error al actualizar retenciones",
                code="business_error",
                status=500,
                details={"exception": str(e)}
            )

        # =========================================================
        # 7. RESPONSE
        # =========================================================
        return {
            "file": supplier_file.id,
            "records": parsed["records"],
            "withholding_updates": withholding_updates,
        }
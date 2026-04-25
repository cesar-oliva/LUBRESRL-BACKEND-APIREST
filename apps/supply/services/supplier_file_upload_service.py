import os
from apps.common.exceptions.errors import AppError
from django.db import transaction
import logging
from apps.supply.builders.supplier_file_paths_builder import SupplierFilePathBuilder
from apps.supply.storage.supplier_file_storage import SupplierFileStorage
from apps.supply.pipelines.supplier_file_upload_pipeline import SupplierFileUploadPipeline
from apps.supply.services.supplier_file_service import SupplierFileService
from apps.supply.services.supplier_withholding_gross_service import SupplierWithholdingGrossService
from apps.supply.cache.supplier_file_index import SupplierFileIndex

logger = logging.getLogger(__name__)

class SupplierFileUploadService:
    """
    Servicio orquestador del proceso completo de carga de archivos de proveedores.

    Coordina:
        - Validación del archivo
        - Procesamiento (pipeline)
        - Construcción de rutas
        - Almacenamiento en disco
        - Persistencia en base de datos
        - Aplicación de lógica de negocio
    """

    def __init__(self):
        """
        Inicializa los servicios necesarios para el flujo.
        """
        self.file_service = SupplierFileService()
        self.withholding_service = SupplierWithholdingGrossService()

    def execute(self, uploaded_file):
        """
        Ejecuta el pipeline completo de carga de archivos de proveedores.

        Flujo general:
            1. Valida que el archivo exista.
            2. Lee el contenido en bytes.
            3. Procesa el archivo (decode + parse + validaciones).
            4. Genera rutas de almacenamiento.
            5. Guarda archivo original (TXT) y datos procesados (JSON).
            6. Persiste metadata del archivo en base de datos.
            7. Ejecuta lógica de negocio sobre los registros.
            8. Registra log de éxito del proceso.
            9. Devuelve resultado consolidado.

        Transacciones:
            - Las operaciones de almacenamiento y base de datos deberían ejecutarse
            dentro de una transacción atómica para evitar estados inconsistentes.

        Returns:
            dict:
                - file (int): ID del registro del archivo en base de datos.
                - records (list[dict]): Registros procesados del archivo.
                - withholding_updates: Resultado de la lógica de negocio aplicada.

        Raises:
            AppError:
                - Si el archivo no es válido.
                - Si falla el procesamiento, almacenamiento o persistencia.
                - Si ocurre un error inesperado en el pipeline.
        """
        try:
            if not uploaded_file:
                raise AppError("Archivo no proporcionado", "file_not_provided", 400)

            raw = uploaded_file.read()
            if not raw:
                raise AppError("Archivo vacío", "empty_file", 400)

            parsed = SupplierFileUploadPipeline.run(raw)

            paths = SupplierFilePathBuilder.build()

            with transaction.atomic():
                SupplierFileStorage.ensure_dir(paths["base_dir"])
                SupplierFileStorage.save_txt(paths["txt_path"], raw)
                SupplierFileStorage.save_json(paths["json_path"], parsed["records"])
                
                index = SupplierFileIndex()
                index.build()

                supplier_file = self.file_service.create_file_record({
                    "file_path": paths["txt_path"],
                    "processed": True,
                    "log": f"Filas: {len(parsed['records'])}"
                })

                withholding_updates = self.withholding_service.update_from_records(
                    parsed["records"]
                )
                
                logger.info("Archivo procesado correctamente", extra={
                    "file_id": supplier_file.id,
                    "records": len(parsed["records"]),
                    "withholding_updates": len(withholding_updates) if withholding_updates else 0
                })

            return {
                "file": supplier_file.id,
                "records": parsed["records"],
                "withholding_updates": withholding_updates,
            }

        except AppError:
            raise

        except Exception as e:
            raise AppError(
                message="Error inesperado en el upload pipeline",
                code="upload_pipeline_error",
                status=500,
                details={"exception": str(e)}
            )
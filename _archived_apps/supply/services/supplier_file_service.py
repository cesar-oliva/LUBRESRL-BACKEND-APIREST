import os
from django.conf import settings
from apps.supply.repositories.supplier_file_repository import SupplierFileRepository


class SupplierFileService:
    """
    Servicio encargado de la lógica de negocio relacionada con archivos de proveedores.
    Actúa como capa intermedia entre el pipeline y el repositorio.
    """
    def __init__(self):
        """
        Inicializa el servicio con su repositorio correspondiente.
        """
        self.repo = SupplierFileRepository()

    def create_file_record(self, data: dict):
        """
        Crea un registro de archivo procesado en la base de datos.

        Args:
            data (dict): Información proveniente del pipeline. Se espera:
                - file_path (str): Ruta del archivo guardado.
                - processed (bool, opcional): Indica si el archivo fue procesado correctamente.
                - log (str | dict, opcional): Información adicional del procesamiento.

        Returns:
            object: Instancia creada por el repositorio (modelo persistido).

        Raises:
            AppError: Si falta información crítica (file_path).
        """
        if "file_path" not in data:
            raise AppError(
                message="El pipeline no devolvió file_path",
                code="missing_file_path",
                status=500,
                details=data
            )

        return self.repo.create(
            file=data["file_path"],
            processed=data.get("processed", True),
            processing_log=data.get("log"),
        )
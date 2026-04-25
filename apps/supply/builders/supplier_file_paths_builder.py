import os
from datetime import datetime
from django.conf import settings


class SupplierFilePathBuilder:
    """
    Construye rutas de archivos para almacenamiento de datos de proveedores,
    organizados por período (año-mes).
    """

    @staticmethod
    def build():
        """
        Genera las rutas necesarias para guardar archivos TXT y JSON
        en una estructura de carpetas basada en la fecha actual.

        Returns:
            dict: Diccionario con:
                - base_dir (str): Directorio base donde se guardarán los archivos.
                - txt_path (str): Ruta completa del archivo TXT.
                - json_path (str): Ruta completa del archivo JSON.
                - folder (str): Nombre de la carpeta (formato YYYY-MM).

        Detalle:
            - Usa la fecha actual para generar una carpeta mensual (ej: "2026-04").
            - Construye la ruta base dentro de MEDIA_ROOT:
              /documents/supply/withholding/YYYY-MM
            - Los archivos se nombran con el mismo formato del folder.
        """
        folder_name = datetime.now().strftime("%Y-%m")

        base_dir = os.path.join(
            settings.MEDIA_ROOT,
            "documents",
            "supply",
            "withholding",
            folder_name
        )

        return {
            "base_dir": base_dir,
            "txt_path": os.path.join(base_dir, f"{folder_name}.txt"),
            "json_path": os.path.join(base_dir, f"{folder_name}.json"),
            "folder": folder_name,
        }
import os
import json
from django.conf import settings


class SupplierFileIndex:
    """
    Índice en memoria de registros de proveedores organizados por CUIT.

    Objetivo:
        - Evitar recorridos de filesystem en cada request
        - Permitir búsquedas O(1) por CUIT
        - Centralizar datos ya procesados desde archivos JSON

    Diseño:
        - Lazy loading (se construye bajo demanda)
        - Cache en memoria (_index)
        - Fuente de verdad: archivos JSON en MEDIA_ROOT
        - Centralizar datos ya procesados
    """

    BASE_PATH = os.path.join(
        settings.MEDIA_ROOT,
        "documents/supply/withholding",
    )

    def __init__(self):
        """
        Inicializa el índice en memoria.

        _index:
            - dict[str, list[dict]]
            - clave: CUIT
            - valor: lista de registros asociados
        """
        self._index = None

    # =========================================================
    # BUILD INDEX
    # =========================================================
    def build(self) -> dict:
        """
        Construye el índice en memoria a partir de todos los archivos JSON existentes.

        Flujo:
            1. Verifica existencia del directorio base.
            2. Recorre todas las carpetas de períodos (YYYY-MM).
            3. Localiza el archivo JSON correspondiente.
            4. Carga registros desde JSON.
            5. Agrupa registros por CUIT en un diccionario.
            6. Guarda el índice en memoria.

        Returns:
            dict:
                - clave: CUIT (str)
                - valor: lista de registros (list[dict])

        Nota:
            - Este método es costoso en I/O (lectura de archivos).
            - Debe ejecutarse solo cuando los datos cambian (no por request).
        """

        index = {}

        if not os.path.exists(self.BASE_PATH):
            return index

        for folder_name in os.listdir(self.BASE_PATH):

            folder_path = os.path.join(self.BASE_PATH, folder_name)

            if not os.path.isdir(folder_path):
                continue

            json_path = os.path.join(folder_path, f"{folder_name}.json")

            if not os.path.exists(json_path):
                continue

            with open(json_path, "r", encoding="utf-8") as f:
                records = json.load(f)

                for record in records:
                    cuit = record.get("CUIT")

                    if not cuit:
                        continue

                    index.setdefault(cuit, []).append(record)

        self._index = index
        return index

    # =========================================================
    # GET INDEX
    # =========================================================
    def get_index(self) -> dict:
        """
        Devuelve el índice en memoria.

        Comportamiento:
            - Si el índice no existe, lo construye (lazy loading).
            - Si ya existe, lo reutiliza (cache en memoria).

        Returns:
            dict: índice CUIT → registros
        """
        if self._index is None:
            return self.build()

        return self._index

    # =========================================================
    # QUERY
    # =========================================================
    def search_by_cuit(self, cuit: str) -> list:
        """
        Busca registros asociados a un CUIT específico.

        Flujo:
            1. Obtiene índice en memoria.
            2. Realiza lookup directo O(1).
            3. Retorna lista de registros o lista vacía.

        Args:
            cuit (str): CUIT a buscar.

        Returns:
            list[dict]: Registros asociados al CUIT.
        """
        return self.get_index().get(cuit, [])
import os
import json
from django.conf import settings
from apps.common.exceptions.errors import AppError
from apps.supply.cache.supplier_file_index import SupplierFileIndex


class SupplierFileQueryService:
    """
    Servicio encargado de consultas sobre archivos procesados de proveedores.

    Responsabilidad:
        - Servir como capa de consulta sobre datos ya procesados
        - Delegar la búsqueda en el índice en memoria
        - Evitar acceso directo al filesystem desde la capa de presentación
        - Optimizar consultas mediante estructura indexada (CUIT → registros)

    Arquitectura:
        ViewSet → Service → Index (memoria) → Storage (filesystem indirecto)

    Nota:
        - No realiza procesamiento de datos.
        - No modifica información.
        - Su única responsabilidad es lectura/consulta optimizada.
    """  
    def __init__(self):
        """
        Inicializa el servicio con el índice en memoria.

        index:
            Instancia de SupplierFileIndex encargada de:
                - Construcción del índice
                - Búsqueda O(1) por CUIT
        """
        self.index = SupplierFileIndex()

    def search_by_cuit(self, cuit: str) -> list:
        """
        Busca registros asociados a un CUIT específico.

        Flujo:
            1. Consulta el índice en memoria.
            2. Ejecuta búsqueda O(1) por clave CUIT.
            3. Retorna lista de registros encontrados.

        Args:
            cuit (str): CUIT a buscar.

        Returns:
            list[dict]: Registros asociados al CUIT.
                        Retorna lista vacía si no hay coincidencias.

        Nota:
            - La performance depende del estado del índice en memoria.
            - No accede directamente al filesystem.
        """
        return self.index.search_by_cuit(cuit)
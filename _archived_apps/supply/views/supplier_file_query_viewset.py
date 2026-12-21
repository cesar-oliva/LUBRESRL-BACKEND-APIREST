import os
import json

from django.conf import settings
from django.http import StreamingHttpResponse

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from apps.supply.services.supplier_file_query_service import SupplierFileQueryService
from apps.supply.storage.supplier_file_storage import SupplierFileStorage

from apps.common.exceptions.errors import AppError


class SupplierFileQueryViewSet(viewsets.ViewSet):
    """
    ViewSet responsable de la consulta de archivos procesados de proveedores.

    Responsabilidad:
        - Buscar registros procesados por CUIT
        - Acceder a archivos JSON generados por el pipeline
        - Exponer datos históricos de retenciones

    Arquitectura:
        API → ViewSet → lectura de filesystem (JSON) → respuesta

    Nota:
        - Este ViewSet no modifica datos.
        - Solo realiza lectura de archivos generados previamente.
        - Depende directamente del filesystem (MEDIA_ROOT).
    """
    permission_classes = [IsAuthenticated]
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.service = SupplierFileQueryService()
        self.storage = SupplierFileStorage()

    # =========================================================
    # SEARCH BY CUIT
    # =========================================================
    @action(detail=False, methods=["get"], url_path="search-by-cuit/(?P<cuit>[^/]+)")
    def search_by_cuit(self, request, cuit=None):
        """
        Busca registros de retenciones asociados a un CUIT específico
        dentro de todos los archivos JSON procesados.

        Flujo:
            1. Ubica la carpeta base de archivos procesados.
            2. Itera sobre cada carpeta mensual.
            3. Busca el archivo JSON correspondiente.
            4. Carga y filtra registros por CUIT.
            5. Retorna coincidencias acumuladas.

        Args:
            cuit (str): CUIT a buscar.

        Returns:
            Response (200):
                - list[dict]: Registros que coinciden con el CUIT.

        Raises:
            AppError:
                - Si la carpeta base no existe.
        """
        results = self.service.search_by_cuit(cuit)

        return Response(results, status=status.HTTP_200_OK)

    # =========================================================
    # VIEW JSON STREAM
    # =========================================================
    @action(detail=False, methods=["get"], url_path="v(?P<folder_name>[^/.]+)")
    def view_json(self, request, folder_name=None):
        """
        Expone el contenido de un archivo JSON como stream HTTP.

        Flujo:
            1. Construye la ruta del archivo JSON por período.
            2. Valida existencia del archivo.
            3. Abre el archivo en modo streaming.
            4. Retorna respuesta tipo StreamingHttpResponse.

        Args:
            folder_name (str): Nombre del período (YYYY-MM).

        Returns:
            StreamingHttpResponse:
                - Contenido del JSON en formato application/json.

        Raises:
            AppError:
                - Si el archivo JSON no existe.
        """
        path = self.service.get_json_stream_path(folder_name)

        return StreamingHttpResponse(
            self.storage.stream_file(path),
            content_type="application/json",
        )
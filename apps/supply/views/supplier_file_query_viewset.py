import os
import json

from django.conf import settings
from django.http import StreamingHttpResponse

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from apps.common.exceptions.errors import AppError


class SupplierFileQueryViewSet(viewsets.ViewSet):
    """
    Responsabilidad única:
    - Consultar archivos procesados
    - Buscar CUIT
    - Ver JSON
    """

    permission_classes = [IsAuthenticated]

    # =========================================================
    # SEARCH BY CUIT
    # =========================================================
    @action(detail=False, methods=["get"], url_path="search-by-cuit/(?P<cuit>[^/]+)")
    def search_by_cuit(self, request, cuit=None):

        json_folder = os.path.join(
            settings.MEDIA_ROOT,
            "documents/supply/withholding",
        )

        if not os.path.exists(json_folder):
            raise AppError(
                message="Carpeta no encontrada",
                code="folder_not_found",
                status=500,
            )

        results = []

        for folder_name in os.listdir(json_folder):
            folder_path = os.path.join(json_folder, folder_name)

            if not os.path.isdir(folder_path):
                continue

            json_file_path = os.path.join(folder_path, f"{folder_name}.json")

            if not os.path.exists(json_file_path):
                continue

            with open(json_file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                results.extend(
                    [r for r in data if r.get("CUIT") == cuit]
                )

        if not results:
            raise AppError(
                message="CUIT no encontrado",
                code="cuit_not_found",
                status=404,
            )

        return Response(results, status=status.HTTP_200_OK)

    # =========================================================
    # VIEW JSON STREAM
    # =========================================================
    @action(detail=False, methods=["get"], url_path="v(?P<folder_name>[^/.]+)")
    def view_json(self, request, folder_name=None):

        folder_path = os.path.join(
            settings.MEDIA_ROOT,
            f"documents/supply/withholding/{folder_name}",
        )

        json_file_path = os.path.join(folder_path, f"{folder_name}.json")

        if not os.path.exists(json_file_path):
            raise AppError(
                message="JSON no encontrado",
                code="json_not_found",
                status=404,
            )

        def file_iterator(file_path, chunk_size=8192):
            with open(file_path, "rb") as f:
                while chunk := f.read(chunk_size):
                    yield chunk

        return StreamingHttpResponse(
            file_iterator(json_file_path),
            content_type="application/json",
        )
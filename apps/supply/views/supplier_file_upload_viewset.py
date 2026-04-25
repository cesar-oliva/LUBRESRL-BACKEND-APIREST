from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.permissions import IsAuthenticated

from apps.common.exceptions.errors import AppError

from apps.supply.services.supplier_file_upload_service import SupplierFileUploadService


class SupplierFileUploadViewSet(viewsets.ViewSet):
    """
    ViewSet responsable de la carga de archivos de proveedores.

    Responsabilidad única:
        - Recibir archivo desde la API (multipart/form-data)
        - Validar formato básico del archivo
        - Delegar todo el procesamiento al service layer
        - Retornar respuesta HTTP estructurada

    Arquitectura:
        Request → ViewSet → Service → Pipeline → Storage/DB

    Nota:
        - No contiene lógica de negocio.
        - No procesa el contenido del archivo.
        - Solo valida entrada mínima y delega ejecución.
    """
    permission_classes = [IsAuthenticated]
    parser_classes = (MultiPartParser, FormParser)

    # =========================================================
    # UPLOAD FILE
    # =========================================================
    def create(self, request):
        """
        Endpoint de carga de archivo de proveedores.

        Flujo:
            1. Obtiene el archivo desde request.FILES.
            2. Valida que exista el archivo.
            3. Valida formato (.txt).
            4. Llama al servicio de procesamiento.
            5. Devuelve resultado estructurado.

        Returns:
            Response (201):
                - ok (bool)
                - message (str)
                - data (dict): resultado del procesamiento del archivo

        Raises:
            AppError:
                - Si no se envía archivo.
                - Si el formato del archivo no es .txt.
        """

        uploaded_file = request.FILES.get("supplierFile")

        if not uploaded_file:
            raise AppError(
                message="No se subió ningún archivo",
                code="file_not_provided",
                status=400,
            )

        if not uploaded_file.name.lower().endswith(".txt"):
            raise AppError(
                message="Formato incorrecto, se esperaba .txt",
                code="invalid_file_format",
                status=400,
            )

        service = SupplierFileUploadService()

        result = service.execute(uploaded_file)

        return Response(
            {
                "ok": True,
                "message": "Archivo procesado correctamente",
                "data": result,
            },
            status=status.HTTP_201_CREATED,
        )
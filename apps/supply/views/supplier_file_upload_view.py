from rest_framework.decorators import action
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from apps.supply.models.supplier_file_model import SupplierFile
from apps.supply.serializers.supplier_file_serializer import SupplierFileSerializer
from apps.supply.services.process_uploaded_supplier_service import process_uploaded_supplier_file_to_json

class SupplierFileViewSet(viewsets.ModelViewSet):
    queryset = SupplierFile.objects.all().order_by("-uploaded_at")
    serializer_class = SupplierFileSerializer
    parser_classes = (MultiPartParser, FormParser)

    @action(detail=False, methods=["post"], url_path="upload")
    def upload_file(self, request):
        uploaded_file = request.FILES.get("supplierFile")
        if not uploaded_file:
            return Response(
                {"detail": "No se subió ningún archivo"},
                status=status.HTTP_400_BAD_REQUEST
            )

        if not uploaded_file.name.lower().endswith(".txt"):
            return Response(
                {"detail": "Formato incorrecto, se esperaba .txt"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Guardamos el archivo en la DB
        record = SupplierFile.objects.create(file=uploaded_file)

        try:
            uploaded_file.seek(0)
            raw = uploaded_file.read()
            result = process_uploaded_supplier_file_to_json(raw, uploaded_file)
            
            record.processed = True
            record.processing_log = f"Filas: {result.get('rows')} | Encoding: {result.get('encoding')}"
            record.save()

            return Response(
                {"detail": "Archivo procesado correctamente", "result": result},
                status=status.HTTP_201_CREATED
            )

        except Exception as e:
            record.processing_log = str(e)
            record.save()
            return Response(
                {"detail": f"Error procesando archivo: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

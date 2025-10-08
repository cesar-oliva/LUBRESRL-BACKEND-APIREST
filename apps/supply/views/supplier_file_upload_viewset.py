import calendar
import json
from django.conf import settings
import datetime
from decimal import Decimal
from rest_framework.decorators import action
from rest_framework import viewsets, status
from rest_framework.response import Response
from django.http import StreamingHttpResponse
from rest_framework.parsers import MultiPartParser, FormParser
from apps.supply.models.supplier_file_model import SupplierFile
from apps.supply.serializers.supplier_file_serializer import SupplierFileSerializer
from apps.supply.services.process_uploaded_supplier_service import process_uploaded_supplier_file_to_json
import os
from apps.supply.models.withholding_model import Withholding
from apps.supply.models.supplier_withholding_model import SupplierWithholding
from apps.supply.models.supplier_model import Supplier
from apps.supply.models.income_tax_regimen_model import IncomeTaxRegimen

class SupplierFileViewSet(viewsets.ModelViewSet):
    queryset = SupplierFile.objects.all().order_by("-uploaded_at")
    serializer_class = SupplierFileSerializer
    parser_classes = (MultiPartParser, FormParser)

    @action(detail=False, methods=["post"], url_path="upload")
    def upload_file(self, request):
        uploaded_file = request.FILES.get("supplierFile")
        if not uploaded_file:
            return Response({"detail": "No se subió ningún archivo"}, status=status.HTTP_400_BAD_REQUEST)

        if not uploaded_file.name.lower().endswith(".txt"):
            return Response({"detail": "Formato incorrecto, se esperaba .txt"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            raw = uploaded_file.read()
            result = process_uploaded_supplier_file_to_json(raw, uploaded_file)

            print(f"Total registros en JSON: {len(result['records'])}")

            # Guardamos en DB solo la referencia, no el archivo original
            record = SupplierFile.objects.create(
                file=f"documents/supply/{result['txt_file'].split('supply/')[-1]}"
            )
            record.processed = True
            record.processing_log = f"Filas: {result.get('rows')} | Encoding: {result.get('encoding')}"
            record.save()

            # # Actualizamos retención 924 sin ensuciar el view
            withholding_updates = update_supplier_withholding_924(result.get("records", []))

            return Response(
                {
                    "detail": "Archivo procesado y tasas actualizadas",
                    "result": result,
                    "withholding_updates": withholding_updates
                },
                status=status.HTTP_201_CREATED
            )

        except Exception as e:
            return Response(
                {"detail": f"Error procesando archivo: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    
    @action(detail=False, methods=["get"], url_path="view-json/(?P<folder_name>[^/.]+)")
    def view_json(self, request, folder_name=None):
        folder_path = os.path.join(settings.MEDIA_ROOT, f"documents/supply/withholding/{folder_name}")
        json_file_path = os.path.join(folder_path, f"{folder_name}.json")

        if not os.path.exists(json_file_path):
            return Response({"detail": "JSON no encontrado"}, status=404)

        def file_iterator(file_path, chunk_size=8192):
            with open(file_path, "rb") as f:
                while True:
                    chunk = f.read(chunk_size)
                    if not chunk:
                        break
                    yield chunk

        return StreamingHttpResponse(
            file_iterator(json_file_path),
            content_type="application/json"
        )
    
    @action(detail=False, methods=["get"], url_path="search-by-cuit/(?P<cuit>[^/]+)")
    def search_by_cuit(self, request, cuit=None):
        """
        Busca dentro del JSON del mes más reciente o de un mes específico.
        """
        # Definir carpeta con JSONs
        json_folder = os.path.join(settings.MEDIA_ROOT, "documents/supply/withholding")
        
        # Por simplicidad: buscar en todos los meses y devolver coincidencias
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
                matches = [r for r in data if r.get("CUIT") == cuit]
                results.extend(matches)

        if not results:
            return Response({"detail": "CUIT no encontrado"}, status=status.HTTP_404_NOT_FOUND)

        return Response(results, status=status.HTTP_200_OK)
    

def update_supplier_withholding_924(records: list) -> dict:
    """
    Actualiza o crea registros de SupplierWithholding (retención 924) según los datos del JSON.
    :param records: lista de dicts con datos de cada proveedor
    :return: dict con cantidad de registros actualizados y creados
    """
    try:
        gross_income_wh = Withholding.objects.get(pk=924)
    except Withholding.DoesNotExist:
        return {"updated": 0, "created": 0}

    updated_count, created_count = 0, 0

    for supplier in Supplier.objects.all():
        # Buscar el proveedor en el JSON
        match = next((r for r in records if r.get("CUIT") == str(supplier.document_number)), None)
        if not match:
            print(f"No se encontró match para {supplier.document_number}")
            continue

        rate = Decimal(match.get("PORCENTAJE", "0").replace(",", "."))
        start_date = datetime.date.today().replace(day=1)
        last_day = calendar.monthrange(datetime.date.today().year, datetime.date.today().month)[1]
        valid_until = datetime.date.today().replace(day=last_day)
        print(f"Procesando {supplier.document_number}: tasa {rate}, desde {start_date} hasta {valid_until}")
        obj, was_created = SupplierWithholding.objects.update_or_create(
            supplier=supplier,
            withholding=gross_income_wh,
            income_tax_regimen=IncomeTaxRegimen.objects.get(pk='00'),
            defaults={
                "default_tax_rate": rate,
                "start_date": start_date,
                "valid_until": valid_until,
            }
        )

        if was_created:
            created_count += 1
            print(f"Creado SupplierWithholding para {supplier.document_number}")
        else:
            updated_count += 1
            print(f"Actualizado SupplierWithholding para {supplier.document_number}")

    return {"updated": updated_count, "created": created_count}

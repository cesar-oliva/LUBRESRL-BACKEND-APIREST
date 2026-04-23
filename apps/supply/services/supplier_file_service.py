import os
from django.conf import settings

from apps.supply.models.supplier_file_model import SupplierFile

class SupplierFileService:

    @staticmethod
    def create_file_record(data: dict):
        if "txt_file" not in data:
            raise AppError(
                message="El pipeline no devolvió txt_file",
                code="missing_txt_file",
                status=500,
                details=data
            )

        file_path = data["txt_file"].split("supply/")[-1]

        return SupplierFile.objects.create(
            file=f"documents/supply/{file_path}",
            processed=True,
            processing_log=f"Filas: {data.get('rows')} | Encoding: {data.get('encoding')}",
        )
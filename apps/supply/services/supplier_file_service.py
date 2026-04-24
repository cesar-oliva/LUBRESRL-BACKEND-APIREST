import os
from django.conf import settings
from apps.supply.repositories.supplier_file_repository import SupplierFileRepository


class SupplierFileService:

    def __init__(self):
        self.repo = SupplierFileRepository()

    def create_file_record(self, data: dict):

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
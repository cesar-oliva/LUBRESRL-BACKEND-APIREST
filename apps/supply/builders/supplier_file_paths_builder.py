import os
from datetime import datetime
from django.conf import settings


class SupplierFilePathBuilder:

    @staticmethod
    def build():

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
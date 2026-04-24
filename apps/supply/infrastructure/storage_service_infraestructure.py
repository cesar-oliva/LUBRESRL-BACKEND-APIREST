import os
import json
from django.conf import settings


class StorageService:

    @staticmethod
    def ensure_dir(path: str):
        os.makedirs(path, exist_ok=True)

    @staticmethod
    def save_txt(path: str, content: bytes):
        with open(path, "wb") as f:
            f.write(content)

    @staticmethod
    def save_json(path: str, data: dict):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
import os
import json

# =========================
# GUARDA LOS ARCHIVOS EN UN FORMATO ESTANDARIZADO EN EL SISTEMA DE ARCHIVOS
# =========================

@staticmethod
def save_raw_txt(path: str, raw: bytes):
    """
    # Recibe una ruta de archivo (path) y datos en bytes (raw)
    # Abre el archivo en modo escritura binaria ("wb")
    # guarda el contenido exactamente como viene (ej: TXT original)
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)

    with open(path, "wb") as f:
        f.write(raw)

@staticmethod
def save_json(path: str, data):
    """
    # Recibe una ruta de archivo (path) y datos en formato Python (data)
    # Abre el archivo en modo escritura de texto ("w") con codificación UTF-8
    # Guarda el contenido en formato JSON con indentación para legibilidad
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
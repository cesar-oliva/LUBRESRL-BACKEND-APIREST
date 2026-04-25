import os
import json
from django.conf import settings


class SupplierFileStorage:
    """
    Servicio utilitario para manejar operaciones básicas de almacenamiento en disco,
    como creación de directorios y guardado de archivos en distintos formatos.
    """
    @staticmethod
    def ensure_dir(path: str):
        """
        Crea un directorio en la ruta especificada si no existe.

        Args:
            path (str): Ruta del directorio a crear.

        Nota:
            - No lanza error si el directorio ya existe gracias a exist_ok=True.
            - También crea directorios intermedios si es necesario.
        """
        os.makedirs(path, exist_ok=True)

    @staticmethod
    def save_txt(path: str, content: bytes):
        """
        Guarda contenido en un archivo en formato binario.

        Args:
            path (str): Ruta completa del archivo a guardar.
            content (bytes): Contenido a escribir en el archivo.

        Nota:
            - Se usa modo 'wb' (write binary), por lo que el contenido debe ser bytes.
            - Aunque el nombre sugiere texto, puede usarse para cualquier tipo de archivo binario.
        """
        with open(path, "wb") as f:
            f.write(content)

    @staticmethod
    def save_json(path: str, data: dict):
        """
        Guarda un diccionario como archivo JSON en formato legible.

        Args:
            path (str): Ruta completa del archivo JSON a guardar.
            data (dict): Datos a serializar en formato JSON.

        Nota:
            - Usa encoding UTF-8 para soportar caracteres especiales.
            - ensure_ascii=False permite guardar texto con tildes correctamente.
            - indent=2 mejora la legibilidad del archivo generado.
        """
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def read_json(self, path: str):
        """
        Lee y parsea un archivo JSON desde disco.

        Args:
            path (str): Ruta completa del archivo JSON.

        Returns:
            dict | list:
                Contenido del archivo JSON ya deserializado.

        Nota:
            - Asume que el archivo es válido JSON.
            - No maneja errores de parsing (json.JSONDecodeError).
            - Abre el archivo en UTF-8 para soportar caracteres especiales.
        """
        import json

        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)

    def stream_file(self, path: str, chunk_size=8192):
        """
        Genera un stream de lectura de un archivo binario.

        Args:
            path (str): Ruta del archivo a leer.
            chunk_size (int): Tamaño de cada bloque leído en bytes.

        Yields:
            bytes: Fragmentos del archivo en chunks.

        Uso:
            - Ideal para StreamingHttpResponse en Django.
            - Evita cargar archivos grandes en memoria.

        Nota:
            - Lee el archivo en modo binario.
            - Usa lectura incremental para optimizar memoria.
        """
        with open(path, "rb") as f:
            while chunk := f.read(chunk_size):
                yield chunk
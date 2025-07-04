import uuid
import os

def rename_pdf_with_guid(instance, file_name):
    ext = file_name.split('.')[-1].lower()
    if ext != 'pdf':
        raise ValueError("Solo se permiten archivos PDF.")
    
    unique_name = f"{uuid.uuid4()}.{ext}"
    return os.path.join('documents/sma/requirements', unique_name)
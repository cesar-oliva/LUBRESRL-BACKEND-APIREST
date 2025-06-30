import uuid
import os

def Rename_image_with_guid(instance, file_name):
    ext = file_name.split('.')[-1]
    unique_name = f"{uuid.uuid4()}.{ext}"
    return os.path.join('images/rrhh', unique_name)
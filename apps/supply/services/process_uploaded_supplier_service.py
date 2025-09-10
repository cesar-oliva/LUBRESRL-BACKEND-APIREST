import os
import json
from django.conf import settings

def parse_supplier_file(raw_text: str):
    """
    Parsea el contenido del archivo txt de proveedores a una lista de diccionarios
    """
    lines = raw_text.splitlines()
    data = []

    for line in lines:
        if not line.strip() or not line[0].isdigit():
            continue

        cuit = line[0:11].strip()
        cond = line[11:16][2].strip() if len(line[11:16]) >= 3 else ""
        conv = line[16:18].strip()
        desde = line[19:27].strip()
        hasta = line[28:36].strip()
        denominacion = line[40:192].rstrip()
        porcentaje = line[192:197].strip()

        if porcentaje == "-----":
            porcentaje = ""

        record = {
            "CUIT": cuit,
            "COND": cond,
            "CONV": conv,
            "DESDE": desde,
            "HASTA": hasta,
            "DENOMINACION": denominacion,
            "PORCENTAJE": porcentaje,
        }
        data.append(record)

    return data


def process_uploaded_supplier_file_to_json(raw: bytes, uploaded_file):
    """
    Procesa el archivo de proveedores y genera un JSON en MEDIA_ROOT/supply/json/
    """
    # decode bytes
    text = raw.decode("utf-8", errors="ignore")
    records = parse_supplier_file(text)

    # Crear nombre de archivo seguro con timestamp
    base_name = os.path.splitext(os.path.basename(uploaded_file.name))[0]
    import time
    json_filename = f"{base_name}_{int(time.time())}.json"
    json_path = os.path.join(settings.MEDIA_ROOT, "documents/supply/json", json_filename)

    # Crear carpeta si no existe
    os.makedirs(os.path.dirname(json_path), exist_ok=True)

    # Guardar JSON
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

    return {
        "rows": len(records),
        "encoding": "utf-8",
        "json_file": json_path,
        "records": records[:5],  # primeros 5 para debug
    }

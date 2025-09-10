import os
import json
from datetime import datetime
from django.conf import settings

def parse_supplier_file(raw_text: str):
    """
    Parsea el contenido del archivo TXT de proveedores a una lista de diccionarios.
    """
    lines = raw_text.splitlines()
    data = []

    for line in lines:
        # Saltar líneas vacías o que no comiencen con número (CUIT)
        if not line.strip() or not line[0].isdigit():
            continue

        cuit = line[0:11].strip()
        cond = line[11:16][2].strip() if len(line[11:16]) >= 3 else ""
        conv = line[16:18].strip()
        desde = line[20:28].strip()
        hasta = line[30:38].strip()
        denominacion = line[40:192].rstrip()
        porcentaje = line[192:197].strip()

        # Si el valor está vacío o con guiones, lo ponemos en 0
        if not porcentaje or porcentaje == "-----":
            porcentaje_val = 0
        else:
            try:
                porcentaje_val = float(porcentaje)
            except ValueError:
                porcentaje_val = 0

        # ─── REGLA DE NEGOCIO: si conv = "CM", reducir porcentaje a la mitad ───
        if conv == "CM" and porcentaje_val:
            porcentaje_val = porcentaje_val / 2

        # Guardamos porcentaje final como string (siempre)
        porcentaje_final = str(porcentaje_val)

        record = {
            "CUIT": cuit,
            "COND": cond,
            "CONV": conv,
            "DESDE": desde,
            "HASTA": hasta,
            "DENOMINACION": denominacion,
            "PORCENTAJE": porcentaje_final,
        }
        data.append(record)

    return data


def process_uploaded_supplier_file_to_json(raw: bytes, uploaded_file):
    """
    Guarda el TXT y el JSON en MEDIA_ROOT/documents/supply/withholding/YYYY-MM/
    Ambos archivos se nombran con el año-mes: YYYY-MM.txt y YYYY-MM.json
    Además aplica la regla de negocio de porcentaje para CONV == "CM".
    """

    # Decodificar contenido del TXT
    text = raw.decode("utf-8", errors="ignore")

    # Parsear líneas a diccionarios
    records = parse_supplier_file(text)

    # Carpeta año-mes (ej: 2025-09)
    now = datetime.now()
    folder_name = now.strftime("%Y-%m")
    target_dir = os.path.join(settings.MEDIA_ROOT, "documents/supply/withholding", folder_name)
    os.makedirs(target_dir, exist_ok=True)

    # Archivos con el mismo nombre que la carpeta
    txt_path = os.path.join(target_dir, f"{folder_name}.txt")
    json_path = os.path.join(target_dir, f"{folder_name}.json")

    # Guardar archivo TXT original
    with open(txt_path, "wb") as f:
        f.write(raw)

    # Guardar archivo JSON ya con la regla aplicada
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

    return {
        "rows": len(records),
        "encoding": "utf-8",
        "txt_file": txt_path,
        "json_file": json_path,
        "records": records[:5],  # primeros 5 registros para debug
    }

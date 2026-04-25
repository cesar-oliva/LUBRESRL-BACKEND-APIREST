from apps.supply.helpers.supplier_file_helpers import (
    is_valid_line,
    extract_cuit,
    extract_cond,
    extract_conv,
    extract_desde,
    extract_hasta,
    extract_denominacion,
)
from apps.supply.rules.withholding_rules import apply_cm_discount
from apps.supply.parsers.percentage_parser import parse_percentage

def parse_supplier_iibb_withholding_rates_from_txt(raw_text: str):
    """
    Procesa un texto plano con registros de proveedores y extrae
    las alícuotas de retención de IIBB en una estructura de datos.

    Args:
        raw_text (str): Contenido completo del archivo TXT.

    Returns:
        list[dict]: Lista de registros parseados, donde cada registro contiene:
            - CUIT (str)
            - COND (str)
            - CONV (str)
            - DESDE (str)
            - HASTA (str)
            - DENOMINACION (str)
            - PORCENTAJE (float)

    Flujo:
        1. Divide el texto en líneas.
        2. Filtra solo las líneas válidas (`is_valid_line`).
        3. Extrae campos usando posiciones fijas (formato posicional).
        4. Convierte el porcentaje a float.
        5. Aplica reglas de negocio (`apply_cm_discount`).
        6. Acumula los registros en una lista.

    Nota:
        - Depende de múltiples funciones auxiliares (`extract_*`, `parse_percentage`).
        - Asume que cada línea sigue un formato estructurado por posiciones.
        - No valida longitudes mínimas de línea (puede ser un punto de mejora).
    """
    lines = raw_text.splitlines()
    records = []

    for line in lines:

        if not is_valid_line(line):
            continue

        record = {
            "CUIT": extract_cuit(line),
            "COND": extract_cond(line),
            "CONV": extract_conv(line),
            "DESDE": extract_desde(line),
            "HASTA": extract_hasta(line),
            "DENOMINACION": extract_denominacion(line),
            "PORCENTAJE": parse_percentage(line[192:197]),
        }

        record = apply_cm_discount(record)

        records.append(record)

    return records
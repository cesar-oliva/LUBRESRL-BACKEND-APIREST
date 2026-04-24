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

        # ✔ aplicar regla de negocio
        record = apply_cm_discount(record)

        records.append(record)

    return records
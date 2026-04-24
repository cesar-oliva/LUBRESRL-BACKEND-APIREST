def apply_cm_discount(record: dict) -> dict:
    if record["CONV"] == "CM":
        record["PORCENTAJE"] /= 2
    return record
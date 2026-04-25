def apply_cm_discount(record: dict) -> dict:
    """
    Aplica una regla de negocio sobre el registro:
    reduce el porcentaje a la mitad si corresponde a Convenio Multilateral (CM).

    Args:
        record (dict): Registro con datos del proveedor. Se espera que contenga:
            - "CONV" (str): Código de convenio.
            - "PORCENTAJE" (float): Alícuota de retención.

    Returns:
        dict: El mismo registro con el porcentaje ajustado si aplica.

    Regla:
        - Si "CONV" == "CM", el "PORCENTAJE" se divide por 2.

    Nota:
        - La función modifica el diccionario original (mutación in-place).
        - No valida existencia de claves ni tipos (asume estructura correcta).
    """
    record = record.copy()
    
    if record.get("CONV") == "CM" and isinstance(record.get("PORCENTAJE"), (int, float)):
        record["PORCENTAJE"] /= 2
    return record
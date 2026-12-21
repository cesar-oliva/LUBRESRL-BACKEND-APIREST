import logging

logger = logging.getLogger(__name__)

def parse_percentage(value: str) -> float:
    """
    Convierte un valor de texto a porcentaje en formato float.

    Args:
        value (str): Valor a convertir (puede venir como texto numérico o placeholder).

    Returns:
        float: Porcentaje convertido a número.
               Devuelve 0.0 si el valor es inválido o no convertible.

    Reglas:
        - Si el valor es vacío o igual a "-----", se considera nulo → retorna 0.0.
        - Si el valor es numérico, se convierte usando float().
        - Si falla la conversión, retorna 0.0.

    Nota:
        - No lanza excepciones: siempre devuelve un float válido.
        - Puede adaptarse si necesitás distinguir entre "0 real" y "dato inválido".
    """
    if not value or value == "-----":
        return 0.0

    try:
        return float(value)
    except ValueError:
        logger.warning(f"Valor inválido de porcentaje: {value}")
        return 0.0

@staticmethod
def is_valid_line(line: str) -> bool:
    """
    Determina si una línea es válida para procesar.

    Args:
        line (str): Línea de texto a evaluar.

    Returns:
        bool: True si la línea no está vacía (ignorando espacios)
              y comienza con un dígito.

    Nota:
        - `line.strip()` elimina espacios en blanco para verificar contenido real.
        - `line[0].isdigit()` asume que las líneas válidas comienzan con un número.
    """
    return bool(line.strip()) and line[0].isdigit()

@staticmethod
def extract_cuit(line): 
    """
    Extrae el CUIT desde la línea.

    Args:
        line (str): Línea completa.

    Returns:
        str: CUIT (posiciones 0 a 10).

    Nota:
        - Se usa slicing fijo basado en formato posicional.
        - `strip()` elimina espacios sobrantes.
    """
    return line[0:11].strip()

@staticmethod
def extract_cond(line):
    """
    Extrae la condición desde un segmento específico de la línea.

    Args:
        line (str): Línea completa.

    Returns:
        str: Carácter de condición (tercer carácter del segmento 11–15),
             o string vacío si no hay suficiente longitud.

    Nota:
        - Primero toma `line[11:16]`.
        - Luego accede al índice 2 de ese segmento.
    """
    seg = line[11:16]
    return seg[2].strip() if len(seg) >= 3 else ""

@staticmethod
def extract_conv(line): 
    """
    Extrae el código de convenio.

    Args:
        line (str): Línea completa.

    Returns:
        str: Código (posiciones 16 a 17).
    """
    return line[16:18].strip()

@staticmethod
def extract_desde(line): 
    """
    Extrae la fecha 'desde'.

    Args:
        line (str): Línea completa.

    Returns:
        str: Fecha desde (posiciones 20 a 27).

    Nota:
        - Generalmente en formato YYYYMMDD u otro formato fijo.
    """
    return line[20:28].strip()

@staticmethod
def extract_hasta(line): 
    """
    Extrae la fecha 'hasta'.

    Args:
        line (str): Línea completa.

    Returns:
        str: Fecha hasta (posiciones 30 a 37).
    """
    return line[30:38].strip()

@staticmethod
def extract_denominacion(line): 
    """
    Extrae la denominación o nombre.

    Args:
        line (str): Línea completa.

    Returns:
        str: Texto de denominación (posiciones 40 a 191).

    Nota:
        - `rstrip()` elimina espacios a la derecha pero conserva los de la izquierda.
    """
    return line[40:192].rstrip()

@staticmethod
def extract_percentage(line):
    """
    Extrae y parsea un porcentaje desde la línea.

    Args:
        line (str): Línea completa.

    Returns:
        float | None: Porcentaje parseado o el valor que devuelva `_parse_percentage`.

    Nota:
        - Toma el segmento 192 a 196.
        - Depende de la función `_parse_percentage` para convertir el valor.
    """
    return _parse_percentage(line[192:197])
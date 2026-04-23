import inspect
import os

def get_context(step: str):
    """
    Devuelve información del punto donde se llamó a la función.
    
    - function: nombre de la función llamadora
    - file: archivo donde ocurrió
    - step: etapa lógica del proceso (definida manualmente)
    """
    frame = inspect.stack()[2]  # más estable que f_back

    return {
        "function": frame.function,
        "file": os.path.basename(frame.filename),  # más limpio
        "line": frame.lineno,
        "step": step,
    }
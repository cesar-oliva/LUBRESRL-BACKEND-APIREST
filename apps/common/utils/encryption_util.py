from django.contrib.auth.hashers import make_password, check_password


def encrypt_password(raw_password: str) -> str:
    """
    Encripta la contraseña en texto plano usando el algoritmo por defecto de Django.
    """
    return make_password(raw_password)


def is_password_encrypted(password: str) -> bool:
    """
    Verifica si una contraseña ya está en formato encriptado (hash).
    """
    return password.startswith("pbkdf2_")


def verify_password(raw_password: str, hashed_password: str) -> bool:
    """
    Compara una contraseña en texto plano con una encriptada.
    """
    return check_password(raw_password, hashed_password)

from cryptography.fernet import Fernet
from django.conf import settings
import os


FERNET_KEY = FERNET_KEY = settings.FERNET_SECRET_KEY

fernet = Fernet(FERNET_KEY)


def encrypt_password(raw_password: str) -> str:
    return fernet.encrypt(raw_password.encode()).decode()


def decrypt_password(encrypted_password: str) -> str:
    return fernet.decrypt(encrypted_password.encode()).decode()

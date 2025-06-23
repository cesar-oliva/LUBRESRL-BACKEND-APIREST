from cryptography.fernet import Fernet
import os

FERNET_KEY = os.environ.get('FERNET_SECRET_KEY')

fernet = Fernet(FERNET_KEY)

def encrypt_value(value: str) -> str:
    return fernet.encrypt(value.encode()).decode()

def decrypt_value(value: str) -> str:
    return fernet.decrypt(value.encode()).decode()
import os

def ensure_directory_exists(path: str):
    os.makedirs(path, exist_ok=True)
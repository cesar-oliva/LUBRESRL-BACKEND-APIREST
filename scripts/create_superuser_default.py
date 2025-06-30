# python create_superuser.py
import sys
import os
import django
from django.contrib.auth import get_user_model

# Agregar ruta raíz al sys.path para encontrar 'config'
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)
    
# Configurar entorno Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

# Parámetros del superusuario
USERNAME = "admin"
EMAIL = "admin@admin.com"
PASSWORD = os.getenv('ADMIN_PASSWORD')

def create_superuser():
    User = get_user_model()

    if User.objects.using('default').filter(username=USERNAME).exists():
        print(f"⚠️ El superusuario '{USERNAME}' ya existe.")
    else:
        print(f"🛠️ Creando superusuario '{USERNAME}' en base 'default'...")
        User.objects.db_manager('default').create_superuser(
            username=USERNAME,
            email=EMAIL,
            password=PASSWORD
        )
        print("✅ Superusuario creado exitosamente.")

if __name__ == "__main__":
    create_superuser()
import os
import sys
import django
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient

# --- Configuración Django ---
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../../.."))
sys.path.insert(0, project_root)
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from apps.tenant.services.dynamic_db_loader_service import loadDynamicDatabases
from apps.tenant.utils.tenant_context_util import setCurrentTenant
from apps.supply.models.supplier_model import Supplier

User = get_user_model()


def before_all(context):
    # Cargar tenants y DB dinámicas
    loadDynamicDatabases(force_reload=True)
    setCurrentTenant("tenant")
    context.databases = ["default", "tenant"]

def before_scenario(context, scenario):
    # Crear cliente DRF autenticado
    context.client = APIClient()
    try:
        admin_user = User.objects.get(username="admin")
    except User.DoesNotExist:
        admin_user = User.objects.create_superuser(username="admin", password="admin", email="admin@admin.com")
    context.client.force_authenticate(user=admin_user)

    # Forzar el host correcto para el middleware de tenant
    context.client.defaults['HTTP_HOST'] = 'tenant.local:9000'

    # Limpiar proveedores antes de cada escenario
    Supplier.objects.using('tenant').all().delete()
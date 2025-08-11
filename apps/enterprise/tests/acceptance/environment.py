from apps.tenant.utils.tenant_context_util import (
    setCurrentTenant,
)  # Ajusta según tu módulo real
from apps.tenant.services.dynamic_db_loader_service import loadDynamicDatabases
from django.conf import settings
import logging


logger = logging.getLogger(__name__)


def before_all(context):
    logger.info("Ejecutando loadDynamicDatabases en before_all")
    loadDynamicDatabases(force_reload=True)
    context.databases = ["default", "intrasrl", "lubresrl"]
    # Confirma que la conexión 'lubresrl' está registrada
    if "lubresrl" not in settings.DATABASES:
        raise Exception(
            "La conexión 'lubresrl' NO está registrada en settings.DATABASES"
        )

    print(f"Conexiones de DB cargadas: {list(settings.DATABASES.keys())}")
    setCurrentTenant("lubresrl")


def before_scenario(context, scenario):
    pass


def after_scenario(context, scenario):
    print("Environment.py loaded")
    # Aquí podrías limpiar algo después de cada escenario
    pass

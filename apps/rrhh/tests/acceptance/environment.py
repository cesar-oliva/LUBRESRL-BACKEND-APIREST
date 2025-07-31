import logging
import os
import django

logger = logging.getLogger(__name__)


def before_all(context):
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    django.setup()

    # Ahora que Django está listo, importá lo que necesites
    from apps.tenant.services.dynamic_db_loader_service import loadDynamicDatabases
    from apps.tenant.utils.tenant_context_util import setCurrentTenant
    from django.conf import settings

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

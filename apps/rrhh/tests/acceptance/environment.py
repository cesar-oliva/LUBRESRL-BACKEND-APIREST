import os
import sys
import django

project_root = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../../../../..")
)
sys.path.insert(0, project_root)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

django.setup()

from apps.tenant.utils.tenant_context_util import setCurrentTenant
from apps.tenant.services.dynamic_db_loader_service import loadDynamicDatabases
from apps.rrhh.models.contract_model import Contract
from apps.rrhh.models.vacation_summary_model import VacationSummary
from apps.rrhh.models.vacation_trip_model import VacationTrip
from apps.rrhh.models.employment_agreement_model import EmploymentAgreement
from apps.rrhh.models.social_security_model import SocialSecurity
from apps.rrhh.models.type_of_contract_model import TypeOfContract
from apps.rrhh.models.employee_model import Employee

from django.conf import settings
import logging

logger = logging.getLogger(__name__)


def before_all(context):
    logger.debug(f"[Enviroment] Ejecutando loadDynamicDatabases...")
    loadDynamicDatabases(force_reload=True)

    logger.debug(f"[Enviroment] Seteando conexiones de base de datos...")
    databases_env = os.getenv("DATABASES_LIST", "")
    context.databases = [
        db.strip() for db in databases_env.split(",") if db.strip()
    ]

    for db_name in context.databases:
        if db_name not in settings.DATABASES:
            raise Exception(
                logger.debug(
                    f"[Enviroment] La conexión '{db_name}' NO está registrada en settings.DATABASES"
                )
            )

    logger.debug(
        f"[Enviroment] Conexiones de DB cargadas: {list(settings.DATABASES.keys())}"
    )

    tenants = [db for db in context.databases if db != "default"]
    if tenants:
        setCurrentTenant(tenants[0])
        logger.debug(f"[Enviroment] Tenant actual seteado a: {tenants[0]}")
    else:
        logger.debug(f"[Enviroment] No se encontró ningún tenant para setear.")


def before_scenario(context, scenario):
    VacationTrip.objects.all().delete()
    VacationSummary.objects.all().delete()
    Contract.objects.all().delete()
    SocialSecurity.objects.all().delete()
    TypeOfContract.objects.all().delete()
    EmploymentAgreement.objects.all().delete()
    Employee.objects.all().delete()

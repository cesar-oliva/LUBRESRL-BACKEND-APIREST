import os
import sys
import django

# 📍 Añadir el path del proyecto a PYTHONPATH
project_root = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../../../../..")
)
sys.path.insert(0, project_root)

# ⚙️ Configurar settings de Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

# ✅ Inicializar Django
django.setup()

# 📦 Ahora puedes importar modelos y servicios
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


def before_all(context):
    print("⚙️ Ejecutando loadDynamicDatabases...")
    loadDynamicDatabases(force_reload=True)

    print("�️ Seteando conexiones de base de datos...")
    databases_env = os.getenv("DATABASES_LIST", "")
    context.databases = [
        db.strip() for db in databases_env.split(",") if db.strip()
    ]

    # 🔍 Verificar que todas las conexiones estén registradas
    for db_name in context.databases:
        if db_name not in settings.DATABASES:
            raise Exception(
                f"❌ La conexión '{db_name}' NO está registrada en settings.DATABASES"
            )

    print(f"✅ Conexiones de DB cargadas: {list(settings.DATABASES.keys())}")

    # 📌 Establecer tenant inicial (el primero de la lista que no sea "default")
    tenants = [db for db in context.databases if db != "default"]
    if tenants:
        setCurrentTenant(tenants[0])
        print(f"🏷 Tenant actual seteado a: {tenants[0]}")
    else:
        print("⚠️ No se encontró ningún tenant para setear.")


def before_scenario(context, scenario):
    VacationTrip.objects.all().delete()
    VacationSummary.objects.all().delete()
    Contract.objects.all().delete()
    SocialSecurity.objects.all().delete()
    TypeOfContract.objects.all().delete()
    EmploymentAgreement.objects.all().delete()
    Employee.objects.all().delete()

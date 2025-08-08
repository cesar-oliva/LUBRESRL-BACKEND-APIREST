import os
import django

# Setear entorno si no está seteado (solo útil cuando behave se ejecuta directamente)
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

# Importante: inicializar Django antes de importar modelos
django.setup()

from django.conf import settings
from apps.tenant.services.dynamic_db_loader_service import loadDynamicDatabases
from apps.tenant.utils.tenant_context_util import setCurrentTenant
from apps.rrhh.models.type_of_contract_model import TypeOfContract
from apps.rrhh.models.social_security_model import  SocialSecurity
from apps.rrhh.models.employment_agreement_model import  EmploymentAgreement
from apps.rrhh.models.employee_model import  Employee
from apps.rrhh.models.contract_model import  Contract

def before_all(context):
    print("⚙️ Ejecutando loadDynamicDatabases...")
    loadDynamicDatabases(force_reload=True)
    
    print("�️ Seteando conexiones de base de datos...")
    context.databases = ['intrasrl', 'lubresrl']

    if 'lubresrl' not in settings.DATABASES:
        raise Exception("La conexión 'lubresrl' NO está registrada en settings.DATABASES")

    print(f"✅ Conexiones de DB cargadas: {list(settings.DATABASES.keys())}")
    setCurrentTenant('lubresrl')
    
# ✅ Hook que se ejecuta antes de cada escenario
def before_scenario(context, scenario):
    print(f"🧹 Limpiando datos antes del escenario: {scenario.name}")  
    
    Contract.objects.all().delete()
    Employee.objects.all().delete()
    TypeOfContract.objects.all().delete()
    SocialSecurity.objects.all().delete()
    EmploymentAgreement.objects.all().delete()
from django.core.management.base import BaseCommand
from django.core.management import call_command
from apps.tenant.utils.dynamic_databases_util import loadDynamicDatabases
from django.db import connections
import logging

logger = logging.getLogger(__name__)

class Command(BaseCommand):
    help = 'Carga las bases de datos dinámicas y ejecuta migrate en cada una'

    def handle(self, *args, **options):
        self.stdout.write("🚀 Cargando bases dinámicas...")
        loadDynamicDatabases()

        dbs = list(connections.databases.keys())
        self.stdout.write(f"DEBUG: bases cargadas: {dbs}")

        for alias in dbs:
            if alias == 'default':
                continue
            self.stdout.write(f"▶️ Migrando base: {alias}")
            try:
                call_command('migrate', database=alias)
                self.stdout.write(self.style.SUCCESS(f"✔ Migración completada en {alias}"))
            except Exception as e:
                self.stderr.write(f"❌ Error en {alias}: {e}")

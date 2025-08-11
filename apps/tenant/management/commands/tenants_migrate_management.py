# python manage.py tenants_migrate
# python manage.py tenants_migrate --app=users


from django.core.management import call_command
from django.core.management.base import BaseCommand
from django.conf import settings
from apps.tenant.services.dynamic_db_loader_service import loadDynamicDatabases


class Command(BaseCommand):
    help = "Aplica migraciones en todas las bases de datos de los tenants. Puedes especificar una app con --app"

    def add_arguments(self, parser):
        parser.add_argument(
            "--app",
            type=str,
            help="Nombre de la app que deseas migrar (opcional). Si se omite, migrará todas las apps.",
        )

    def handle(self, *args, **options):
        app_name = options.get("app")

        self.stdout.write(
            self.style.NOTICE("🚀 Cargando bases de datos dinámicas...")
        )
        loadDynamicDatabases()

        for db_alias in settings.DATABASES.keys():
            if db_alias == "default":
                continue  # Omitir si no quieres migrar la base 'default'

            self.stdout.write(
                self.style.NOTICE(f"\n🔄 Migrando base de datos: {db_alias}")
            )

            try:
                if app_name:
                    call_command(
                        "migrate",
                        app_name,
                        database=db_alias,
                        interactive=False,
                        verbosity=1,
                    )
                else:
                    call_command(
                        "migrate",
                        database=db_alias,
                        interactive=False,
                        verbosity=1,
                    )

                self.stdout.write(
                    self.style.SUCCESS(f"✅ Migración exitosa en '{db_alias}'")
                )

            except Exception as e:
                self.stdout.write(
                    self.style.ERROR(f"❌ Error al migrar '{db_alias}': {e}")
                )

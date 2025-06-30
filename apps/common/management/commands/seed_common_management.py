from django.core.management.base import BaseCommand
from apps.common.models.gender_model import Gender

class Command(BaseCommand):
    help = 'Cargar datos de semilla al iniciar el servidor'

    def handle(self, *args, **kwargs):
        # Aquí puedes definir los datos de semilla
        # Si ya existen registros con estas claves, evita crear duplicados
        if not Gender.objects.exists():
            Gender.objects.create(
                description = 'Female'
            )
            Gender.objects.create(
                description = 'Male'
            )
            self.stdout.write(self.style.SUCCESS('¡Datos de Gender cargados con éxito!'))
        else:
            self.stdout.write(self.style.WARNING('El registro de Gender ya existe.'))


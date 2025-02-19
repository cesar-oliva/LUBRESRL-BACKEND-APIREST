from django.apps import AppConfig

class CommonConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'common'

    # def ready(self):
    #     # Importa y ejecuta el comando para cargar los datos
    #     from django.core.management import call_command
    #     call_command('seed_common')  # Llama al comando seed_data que hemos definido 
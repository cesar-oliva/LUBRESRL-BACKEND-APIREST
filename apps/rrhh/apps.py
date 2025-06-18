import os
from django.apps import AppConfig

class RrhhConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.rrhh'

"""     def ready(self):
        if os.environ.get('RUN_MAIN') != 'true':  
            return

        from .scheduler import init_scheduler
        init_scheduler()  """
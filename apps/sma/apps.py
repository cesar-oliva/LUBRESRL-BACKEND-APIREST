from django.apps import AppConfig
import sys


class SmaConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.sma'
    
"""     def ready(self):
        if any(cmd in sys.argv for cmd in ['migrate', 'makemigrations', 'collectstatic']):
            return  # ← evita ejecutar el scheduler en estos comandos

        from apps.sma.schedulers.update_fire_extinguisher_status_scheduler import start
        start()
 """
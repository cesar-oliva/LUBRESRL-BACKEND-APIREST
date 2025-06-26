from django.apps import AppConfig


class TenantConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.tenant'

    def ready(self):
        from apps.tenant.utils.dynamic_databases_util import loadDynamicDatabases
        loadDynamicDatabases()

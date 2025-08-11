from django.apps import AppConfig
import os


class TenantConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.tenant"

    def ready(self):
        import sys

        if "test" in sys.argv or "behave" in sys.argv:
            from apps.tenant.services.dynamic_db_loader_service import (
                loadDynamicDatabases,
            )

            loadDynamicDatabases(force_reload=True)

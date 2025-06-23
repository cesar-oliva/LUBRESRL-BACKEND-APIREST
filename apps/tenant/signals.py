from django.core.signals import request_started
from django.dispatch import receiver
from apps.tenant.utils.dynamic_databases_util import loadDynamicDatabases

@receiver(request_started)
def trigger_database_load(sender, **kwargs):
    loadDynamicDatabases()
from django.db import models
from apps.abstract.models.audit_model import Audit
from apps.tenant.utils.tenant_context_util import getCurrentTenant

class TenantQuerySet(models.QuerySet):
    def for_current_tenant(self):
        tenant = getCurrentTenant()
        return self.filter(tenant_db=tenant)

class Tenant(Audit):
    class Meta:
        
        app_label = 'tenant'
        verbose_name = 'tenant'
        verbose_name_plural = 'Companies'
        ordering = ['cuit',]

    def __str__(self):
        return f"{self.name}"

    cuit = models.CharField(primary_key=True, verbose_name='cuit', editable=True, max_length=11)
    name = models.CharField(max_length=190, blank=False, null=False, verbose_name='nombre')
    db_alias = models.CharField(max_length=100, unique=True, null=True, blank=True)
    db_name = models.CharField(max_length=100, null=True, blank=True) 
    db_user = models.CharField(max_length=100, null=True, blank=True)
    encrypted_password = models.CharField(max_length=500, null=True, blank=True)
    db_host = models.CharField(max_length=100, default='localhost', null=True, blank=True)
    db_port = models.CharField(max_length=10, default='3306', null=True, blank=True)



            
            
    
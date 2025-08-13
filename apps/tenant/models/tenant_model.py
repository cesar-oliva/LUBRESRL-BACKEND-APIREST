from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit
from apps.tenant.utils.tenant_context_util import getCurrentTenant
from apps.common.utils.encryption_reverse_util import encrypt_password


class TenantQuerySet(models.QuerySet):
    def for_current_tenant(self):
        tenant = getCurrentTenant()
        return self.filter(tenant_db=tenant)


class Tenant(AbstractAudit):
    class Meta:

        app_label = "tenant"
        verbose_name = "tenant"
        verbose_name_plural = "tenants"
        ordering = [
            "cuit",
        ]

    def __str__(self):
        return f"{self.company}"

    cuit = models.CharField(
        primary_key=True, verbose_name="cuit", editable=True, max_length=11
    )
    company = models.CharField(
        max_length=190, blank=False, null=False, verbose_name="compania"
    )
    db_alias = models.CharField(
        max_length=100, unique=True, null=True, blank=True
    )
    db_name = models.CharField(max_length=100, null=True, blank=True)
    db_user = models.CharField(max_length=100, null=True, blank=True)
    encrypted_password = models.CharField(
        max_length=500, null=True, blank=True
    )
    db_host = models.CharField(
        max_length=100, default="localhost", null=True, blank=True
    )
    db_port = models.CharField(
        max_length=10, default="3306", null=True, blank=True
    )

    def save(self, *args, **kwargs):
        if self.encrypted_password and not self.encrypted_password.startswith(
            "gAAAA"
        ):
            self.encrypted_password = encrypt_password(self.encrypted_password)
        super().save(*args, **kwargs)

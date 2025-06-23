from django.db import models
from abstract.models.audit import Audit
from tenant.utils.crypto_util import encrypt_value, decrypt_value  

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
    database_name = models.CharField(max_length=100, unique=True, null=True, blank=True)
    db_name = models.CharField(max_length=100, null=True, blank=True) 
    db_user = models.CharField(max_length=100, null=True, blank=True)
    encrypted_password = models.CharField(max_length=500, null=True, blank=True)
    db_host = models.CharField(max_length=100, default='localhost', null=True, blank=True)
    db_port = models.CharField(max_length=10, default='3306', null=True, blank=True)



            
            
    
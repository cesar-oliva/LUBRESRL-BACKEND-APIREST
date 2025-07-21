from datetime import timezone
from django.db import models
from apps.abstract.models.audit_base_model import AbstractAudit

# Create your models here.
class ZipCode(AbstractAudit):
    class Meta:
        app_label = 'common'
        verbose_name = 'ZipCode'
        verbose_name_plural = 'ZipCodes'
        ordering = ['code']

    def __str__(self):
        return self.code

    code = models.CharField(verbose_name='codigo postal',primary_key=True,editable=True, max_length=8)    


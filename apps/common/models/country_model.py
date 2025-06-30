from django.db import models
from apps.abstract.models.audit_model import Audit

# Create your models here.
class Country(Audit):
    class Meta:
        app_label = 'common'
        verbose_name = 'Country'
        verbose_name_plural = 'Countries'
        ordering = ['description']

    def __str__(self):
        return self.description

    description = models.CharField(verbose_name='país',max_length=40, blank=False, null=False)

from django.db import models
from apps.abstract.models.audit_base_model import AbstractAudit

# Create your models here.

class Holiday(AbstractAudit):
    class Meta:
        app_label = 'common'
        verbose_name = 'holiday'
        verbose_name_plural = 'holidays'
        ordering = ['date']

    def __str__(self):
        return '{} ({})'.format(self.descripcion, self.fecha.strftime("%d/%m/%y"))

    date= models.DateField(verbose_name='fecha', blank=False, null=False)
    description = models.CharField(verbose_name='descripción', max_length=60, blank=True, null=True)


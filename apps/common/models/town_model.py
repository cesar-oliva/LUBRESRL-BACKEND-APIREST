from django.db import models
from apps.common.models.city_model import City
from apps.common.models.zip_code_model import ZipCode
from apps.abstract.models.audit_base_model import AbstractAudit

# Create your models here.
class Town(AbstractAudit):
    class Meta:
        app_label = 'common'
        verbose_name = 'Town'
        verbose_name_plural = 'Towns'
        ordering = ['description','code']

    city = models.ForeignKey(City, on_delete=models.CASCADE,verbose_name='departamento', blank=True, null=True)
    code = models.ForeignKey(ZipCode, on_delete=models.CASCADE,verbose_name='codigo postal', blank=True, null=True)
    description = models.CharField(verbose_name='localidad',max_length=60, blank=False, null=False)
    
    

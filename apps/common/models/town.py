from django.db import models
from apps.common.models.city import City
from apps.common.models.zipCode import ZipCode
from apps.abstract.models.audit import Audit

# Create your models here.
class Town(Audit):
    class Meta:
        app_label = 'common'
        verbose_name = 'Town'
        verbose_name_plural = 'Towns'
        ordering = ['description','code']

    city = models.ForeignKey(City, on_delete=models.CASCADE,verbose_name='departamento', blank=True, null=True)
    code = models.ForeignKey(ZipCode, on_delete=models.CASCADE,verbose_name='codigo postal', blank=True, null=True)
    description = models.CharField(verbose_name='localidad',max_length=60, blank=False, null=False)
    
    

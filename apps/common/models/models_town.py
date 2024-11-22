from django.db import models
from common.models.models_city import City
from common.models.models_zipCode import ZipCode

# Create your models here.
class Town(models.Model):
    class Meta:
        app_label = 'common'
        verbose_name = 'Town'
        verbose_name_plural = 'Towns'
        ordering = ['description','code']

    description = models.CharField(max_length=60, blank=False, null=False)
    city = models.ForeignKey(City, on_delete=models.CASCADE, blank=True, null=True)
    code = models.ForeignKey(ZipCode, on_delete=models.CASCADE, blank=True, null=True)
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    is_Active = models.BooleanField(default=True)
    
    

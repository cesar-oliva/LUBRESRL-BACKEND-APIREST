from django.db import models
from common.models.models_country import Country

# Create your models here.
class State(models.Model):
    class Meta:
        app_label = 'common'
        verbose_name = 'State'
        verbose_name_plural = 'States'
        ordering = ['description']

    def __str__(self):
        return self.description
    
    description = models.CharField(max_length=40, blank=False, null=False)
    country = models.ForeignKey(Country, on_delete=models.CASCADE, blank=True, null=True)
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now=True) #va cambiando a medida que se actualiza
    is_Active = models.BooleanField(default=True)



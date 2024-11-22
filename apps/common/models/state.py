from django.db import models
from common.models.country import Country
from abstract.models.audit import Audit

# Create your models here.
class State(Audit):
    class Meta:
        app_label = 'common'
        verbose_name = 'State'
        verbose_name_plural = 'States'
        ordering = ['description']

    def __str__(self):
        return self.description
    
    description = models.CharField(max_length=40, blank=False, null=False)
    country = models.ForeignKey(Country, on_delete=models.CASCADE, blank=True, null=True)




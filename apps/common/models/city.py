from django.db import models
from apps.common.models.state import State
from apps.abstract.models.audit import Audit

# Create your models here.
class City(Audit):
    class Meta:
        app_label = 'common'
        verbose_name = 'City'
        verbose_name_plural = 'Cities'
        ordering = ['description']

    def __str__(self):
        return self.description
    
    state = models.ForeignKey(State, on_delete=models.CASCADE, verbose_name='provincia', blank=True, null=True)
    description = models.CharField(verbose_name='departamento',max_length=40, blank=False, null=False)
   


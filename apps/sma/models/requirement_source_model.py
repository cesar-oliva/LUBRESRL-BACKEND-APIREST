from django.db import models
from apps.abstract.models.audit_model import Audit


class RequirementSource(Audit):

    class Meta:
        app_label = 'sma'
        verbose_name = "Requirement Source"
        verbose_name_plural = "Requirement Sources"

    def __str__(self):
        return self.name
    
    name = models.CharField(max_length=100, unique=True)  
    description = models.TextField(blank=True)

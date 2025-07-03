from django.db import models
from apps.abstract.models.audit_model import Audit


class RequirementCategory(Audit):
  
    class Meta:
        app_label = 'sma'
        verbose_name = "Requirement Category"
        verbose_name_plural = "Requirement Categories"

    def __str__(self):
        return self.name
    
    name = models.CharField(max_length=100)  
    description = models.TextField(blank=True)
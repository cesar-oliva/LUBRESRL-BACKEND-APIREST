from django.db import models
from apps.abstract.models.audit_model import Audit

from django.db import models

class Authority(models.Model):
    
    class JurisdictionLevel(models.TextChoices):
        NATIONAL = 'national', 'Nacional'
        PROVINCIAL = 'provincial', 'Provincial'
        MUNICIPAL = 'municipal', 'Municipal'
        INTERNATIONAL = 'international', 'Internacional'
   
    class Meta:
        verbose_name = "Authority"
        verbose_name_plural = "Authorities"

    def __str__(self):
        return f"{self.acronym or ''} - {self.name}".strip(" -")
    
    acronym = models.CharField(max_length=50, blank=True, null=True)  # Ej: S.E.
    name = models.CharField(max_length=255, unique=True)  # Ej: Secretaría de Energía
    jurisdiction = models.CharField(
        max_length=20,
        choices=JurisdictionLevel.choices,
        default=JurisdictionLevel.NATIONAL,
    ) 
    description = models.TextField(blank=True, null=True)
    website = models.URLField(blank=True, null=True)
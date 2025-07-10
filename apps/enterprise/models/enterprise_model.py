from django.db import models
from apps.abstract.models.company_model import Company

# Create your models here.
class Enterprise(Company):
    class Meta:
        app_label = 'enterprise'
        verbose_name = 'enterprise'
        verbose_name_plural = 'Enterprises'
        ordering = ['cuit',]

    def __str__(self):
        return f"{self.name}"
    

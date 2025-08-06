from django.db import models
from apps.common.abstracts.audit_base_abstract import AbstractAudit


class RequirementCategory(AbstractAudit):
  
    class Meta:
        app_label = 'requirement'
        verbose_name = "requirement category"
        verbose_name_plural = "requirement categories"
    
    def __str__(self):
        return self.name

    name = models.CharField(max_length=100,verbose_name='nombre')
    description = models.TextField(verbose_name='descripción')
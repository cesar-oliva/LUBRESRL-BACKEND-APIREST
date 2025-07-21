from django.db import models
from apps.abstract.models.audit_base_model import AbstractAudit
from django.core.validators import MinLengthValidator

class AbstractAsset(AbstractAudit):
 
    class Meta:
        abstract = True
        app_label = 'abstract'
        verbose_name = "asset"
        verbose_name_plural = "assets"


    def __str__(self):
        return f"{self.code} - {self.name}"
    
    acquisition_date = models.DateField(verbose_name= "fecha compra")
    is_active = models.BooleanField(verbose_name= "estado", default=True)
    
    
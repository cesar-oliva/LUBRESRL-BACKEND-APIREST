from django.db import models
from apps.abstract.models.audit_model import Audit
from django.core.validators import MinLengthValidator

class Asset(Audit):
 
    class Meta:
        abstract = True
        app_label = 'abstract'
        verbose_name = "asset"
        verbose_name_plural = "assets"


    def __str__(self):
        return f"{self.code} - {self.name}"
    
    acquisition_date = models.DateField(verbose_name= "fecha compra")
    is_active = models.BooleanField(verbose_name= "estado", default=True)
    
    